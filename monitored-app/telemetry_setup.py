"""Shared OpenTelemetry initialization for FaultLens monitored microservices."""

import logging
import os

from opentelemetry import metrics, trace
from opentelemetry.exporter.otlp.proto.grpc.log_exporter import OTLPLogExporter
from opentelemetry.exporter.otlp.proto.grpc.metric_exporter import OTLPMetricExporter
from opentelemetry.exporter.otlp.proto.grpc.trace_exporter import OTLPSpanExporter
from opentelemetry.instrumentation.django import DjangoInstrumentor
from opentelemetry.instrumentation.psycopg import PsycopgInstrumentor
from opentelemetry.instrumentation.requests import RequestsInstrumentor
from opentelemetry.logs import SeverityNumber, get_logger_provider, set_logger_provider
from opentelemetry.sdk.logs import LoggerProvider
from opentelemetry.sdk.logs.export import BatchLogRecordProcessor
from opentelemetry.sdk.metrics import MeterProvider
from opentelemetry.sdk.metrics.export import PeriodicExportingMetricReader
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import BatchSpanProcessor

_INITIALIZED = False

_LEVEL_TO_SEVERITY = {
    logging.DEBUG: SeverityNumber.DEBUG,
    logging.INFO: SeverityNumber.INFO,
    logging.WARNING: SeverityNumber.WARN,
    logging.ERROR: SeverityNumber.ERROR,
    logging.CRITICAL: SeverityNumber.FATAL,
}


class TraceContextFilter(logging.Filter):
    """Inject current trace_id and span_id onto standard Python log records."""

    def filter(self, record: logging.LogRecord) -> bool:
        span = trace.get_current_span()
        ctx = span.get_span_context() if span else None
        if ctx and ctx.is_valid:
            record.trace_id = format(ctx.trace_id, '032x')
            record.span_id = format(ctx.span_id, '016x')
        else:
            record.trace_id = '0' * 32
            record.span_id = '0' * 16
        return True


class OTelLoggingHandler(logging.Handler):
    """Forward standard Python log records to the OpenTelemetry LoggerProvider."""

    def __init__(self, logger_provider: LoggerProvider | None = None, level: int = logging.INFO) -> None:
        super().__init__(level=level)
        provider = logger_provider or get_logger_provider()
        self._logger = provider.get_logger('faultlens.logging')

    def emit(self, record: logging.LogRecord) -> None:
        try:
            attributes = {
                'logger.name': record.name,
                'code.filepath': record.pathname,
                'code.lineno': record.lineno,
            }
            if hasattr(record, 'trace_id'):
                attributes['trace_id'] = record.trace_id
            if hasattr(record, 'span_id'):
                attributes['span_id'] = record.span_id

            self._logger.emit(
                timestamp=int(record.created * 1_000_000_000),
                severity_number=_LEVEL_TO_SEVERITY.get(record.levelno, SeverityNumber.INFO),
                severity_text=record.levelname,
                body=self.format(record),
                attributes=attributes,
            )
        except Exception:
            self.handleError(record)


def setup_telemetry(service_name: str) -> None:
    """Configure OpenTelemetry traces, metrics, logs, and auto-instrumentation once."""
    global _INITIALIZED
    if _INITIALIZED:
        return
    _INITIALIZED = True

    endpoint = os.environ.get('OTEL_EXPORTER_OTLP_ENDPOINT', 'http://127.0.0.1:4317')
    resource = Resource.create({'service.name': service_name})

    # 1. Traces
    tracer_provider = TracerProvider(resource=resource)
    tracer_provider.add_span_processor(
        BatchSpanProcessor(OTLPSpanExporter(endpoint=endpoint, insecure=True))
    )
    trace.set_tracer_provider(tracer_provider)

    # 2. Metrics
    metric_reader = PeriodicExportingMetricReader(
        OTLPMetricExporter(endpoint=endpoint, insecure=True),
        export_interval_millis=5000,
    )
    metrics.set_meter_provider(MeterProvider(resource=resource, metric_readers=[metric_reader]))

    # 3. Logs
    logger_provider = LoggerProvider(resource=resource)
    logger_provider.add_log_record_processor(
        BatchLogRecordProcessor(OTLPLogExporter(endpoint=endpoint, insecure=True))
    )
    set_logger_provider(logger_provider)

    root_logger = logging.getLogger()
    trace_filter = TraceContextFilter()
    for handler in root_logger.handlers:
        handler.addFilter(trace_filter)

    otel_log_handler = OTelLoggingHandler(logger_provider=logger_provider, level=logging.INFO)
    otel_log_handler.addFilter(trace_filter)
    root_logger.addHandler(otel_log_handler)

    # 4. Auto-instrumentation for Django, outgoing HTTP requests, and PostgreSQL
    DjangoInstrumentor().instrument()
    RequestsInstrumentor().instrument()
    PsycopgInstrumentor().instrument()

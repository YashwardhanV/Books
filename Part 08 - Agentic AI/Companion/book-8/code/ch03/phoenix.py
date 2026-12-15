from observe import record
from opentelemetry.exporter.otlp.proto.http.trace_exporter import (
    OTLPSpanExporter,
)
from opentelemetry.sdk.resources import Resource
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.sampling import ALWAYS_ON


def send() -> str:
    p = TracerProvider(
        resource=Resource({"service.name": "reader-lab"}),
        sampler=ALWAYS_ON,
    )
    sink = OTLPSpanExporter(
        endpoint="http://127.0.0.1:6006/v1/traces",
        timeout=3,
    )
    p.add_span_processor(SimpleSpanProcessor(sink))
    try:
        return record(p, False)
    finally:
        p.shutdown()


if __name__ == "__main__":
    print(send())

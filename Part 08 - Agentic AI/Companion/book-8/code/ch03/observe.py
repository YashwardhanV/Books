import json

from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.sdk.trace.sampling import ALWAYS_ON
from opentelemetry.trace import StatusCode


def fake_model() -> str:
    return "lookup"


def record(provider: TracerProvider, found: bool) -> str:
    tracer = provider.get_tracer("reader")
    span = tracer.start_as_current_span
    with span("question") as root:
        with span("model.plan") as model:
            model.set_attribute("decision", fake_model())
        with span("tool.open"):
            with span("retrieve") as read:
                read.set_attribute("matches", int(found))
                if not found:
                    read.set_status(StatusCode.ERROR, "index down")
        result = "answered" if found else "degraded"
        root.set_attribute("result", result)
        return result


def demo(found: bool) -> list[str]:
    provider = TracerProvider(sampler=ALWAYS_ON)
    sink = InMemorySpanExporter()
    provider.add_span_processor(SimpleSpanProcessor(sink))
    result = record(provider, found)
    rows = [f"result={result}"]
    for event in sink.get_finished_spans():
        rows.append(
            json.dumps(
                {
                    "step": event.name,
                    "status": event.status.status_code.name,
                }
            )
        )
    provider.shutdown()
    return rows


if __name__ == "__main__":
    print(*demo(False), sep="\n")

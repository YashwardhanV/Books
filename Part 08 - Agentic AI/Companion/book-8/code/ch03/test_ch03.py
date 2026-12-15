import subprocess
import sys
from pathlib import Path

from observe import demo, record
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import SimpleSpanProcessor
from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from opentelemetry.sdk.trace.sampling import ALWAYS_ON


def test_degraded() -> None:
    assert "ERROR" in demo(False)[2]
    assert "ERROR" not in "".join(demo(True))


def test_tree() -> None:
    p = TracerProvider(sampler=ALWAYS_ON)
    sink = InMemorySpanExporter()
    p.add_span_processor(SimpleSpanProcessor(sink))
    record(p, False)
    plan, read, tool, root = sink.get_finished_spans()
    assert read.parent.span_id == tool.context.span_id
    assert tool.parent.span_id == root.context.span_id
    assert plan.parent.span_id == root.context.span_id
    assert root.attributes["result"] == "degraded"
    p.shutdown()


def test_listing() -> None:
    d = Path(__file__).parent
    got = subprocess.check_output(
        [sys.executable, str(d / "observe.py")], text=True
    )
    assert got == (d / "expected.txt").read_text()

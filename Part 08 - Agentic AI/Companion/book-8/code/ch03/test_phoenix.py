from unittest.mock import patch

from opentelemetry.sdk.trace.export.in_memory_span_exporter import (
    InMemorySpanExporter,
)
from phoenix import send


def test_export_settings() -> None:
    sink = InMemorySpanExporter()
    with patch(
        "phoenix.OTLPSpanExporter", return_value=sink
    ) as exp:
        assert send() == "degraded"
        assert len(sink.get_finished_spans()) == 4
        exp.assert_called_once_with(
            endpoint="http://127.0.0.1:6006/v1/traces", timeout=3
        )

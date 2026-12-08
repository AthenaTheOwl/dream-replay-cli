"""R-DRM-012 — reference trace adapter."""

from __future__ import annotations

from pathlib import Path

import pytest

from dreamreplay.ingest.trace_loader import (
    TraceToEvalHarnessAdapter,
    events_in_week,
    load_events,
)
from dreamreplay.models import InternalEvent


def test_week_selection_uses_utc_and_iso_year() -> None:
    stamps = [
        "2024-12-29T23:59:00Z",
        "2024-12-29T20:00:00-05:00",
        "2024-12-30T00:00:00",
        "2025-01-06T01:00:00+02:00",
        "2025-01-06T00:00:00Z",
    ]
    events = [InternalEvent(stamp, "action", "tester") for stamp in stamps]
    assert events_in_week(events, "2025-W01") == events[1:4]


@pytest.mark.parametrize("week", ["W49", "2026-W00", "2025-W53"])
def test_week_selection_rejects_invalid_weeks(week: str) -> None:
    with pytest.raises(ValueError, match="ISO week"):
        events_in_week([], week)


def test_week_selection_rejects_undated_evidence() -> None:
    with pytest.raises(ValueError, match="event 1 has invalid ISO timestamp"):
        events_in_week([InternalEvent("", "failure", "tester")], "2026-W49")


def test_adapter_rejects_document_metadata_instead_of_an_agent_trace(tmp_path: Path) -> None:
    document = tmp_path / "documents.jsonl"
    document.write_text('{"timestamp":"2026-12-01","title":"Published note"}\n')
    with pytest.raises(ValueError, match=r"documents\.jsonl:1: .*'kind'"):
        load_events(tmp_path)


def test_adapter_handles_jsonl_only(tmp_path: Path) -> None:
    adapter = TraceToEvalHarnessAdapter()
    assert adapter.can_handle(tmp_path / "x.jsonl") is True
    assert adapter.can_handle(tmp_path / "x.json") is False
    assert adapter.can_handle(tmp_path / "x.txt") is False


def test_load_events_parses_fixture(traces_dir: Path) -> None:
    events = load_events(traces_dir)
    assert len(events) == 14
    kinds = {ev.kind for ev in events}
    assert {"thought", "action", "observation", "failure"} <= kinds


def test_load_events_rejects_bad_json(tmp_path: Path) -> None:
    bad = tmp_path / "bad.jsonl"
    # valid record first so the failure is on line 2, pinning the
    # 1-based line number in the error against off-by-one drift
    bad.write_text(
        '{"timestamp": "t", "kind": "k", "actor": "a"}\n{not json}\n',
        encoding="utf-8",
    )
    with pytest.raises(ValueError, match=r"bad\.jsonl:2: invalid JSON"):
        load_events(tmp_path)


def test_load_events_rejects_unclaimed_file(tmp_path: Path) -> None:
    (tmp_path / "trace.csv").write_text("a,b,c\n", encoding="utf-8")
    with pytest.raises(ValueError, match="no trace adapter claims"):
        load_events(tmp_path)

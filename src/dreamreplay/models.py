from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class InternalEvent:
    timestamp: str
    kind: str
    actor: str
    payload: tuple[tuple[str, str], ...] = field(default_factory=tuple)

    @classmethod
    def from_dict(cls, d: dict) -> "InternalEvent":
        for name in ("timestamp", "kind", "actor"):
            if not isinstance(d.get(name), str) or not d[name].strip():
                raise ValueError(f"trace event requires nonempty string {name!r}")
        raw_payload = d.get("payload", {})
        if not isinstance(raw_payload, dict):
            raise ValueError("trace event payload must be an object")
        items = tuple(
            sorted((str(k), str(v)) for k, v in raw_payload.items())
        )
        return cls(
            timestamp=d["timestamp"],
            kind=d["kind"],
            actor=d["actor"],
            payload=items,
        )

    def payload_dict(self) -> dict[str, str]:
        return dict(self.payload)


@dataclass(frozen=True)
class SpecRequirement:
    id: str
    spec_dir: str
    title: str


@dataclass(frozen=True)
class DecisionRecord:
    id: str
    title: str
    body: str


@dataclass(frozen=True)
class Candidate:
    kind: str
    slug: str
    evidence_count: int
    notes: str
    body: str

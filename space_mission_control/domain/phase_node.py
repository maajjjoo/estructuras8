"""
phase_node.py
Represents a single mission phase as a node in a doubly linked list.
"""

from enum import Enum


class PhaseStatus(Enum):
    PENDING     = "PENDING"
    IN_PROGRESS = "IN PROGRESS"
    COMPLETED   = "COMPLETED"
    ABORTED     = "ABORTED"


class RiskLevel(Enum):
    LOW      = "LOW"
    MEDIUM   = "MEDIUM"
    CRITICAL = "CRITICAL"


class PhaseNode:
    """
    A node in the mission timeline doubly linked list.
    Stores all metadata associated with one mission phase.
    """

    def __init__(
        self,
        name: str,
        duration_minutes: int,
        risk_level: RiskLevel = RiskLevel.LOW,
        notes: str = "",
    ):
        if not name.strip():
            raise ValueError("Phase name cannot be empty.")
        if not isinstance(duration_minutes, int) or duration_minutes <= 0:
            raise ValueError("Duration must be a positive integer.")
        if not isinstance(risk_level, RiskLevel):
            raise TypeError(f"risk_level must be a RiskLevel instance, got {type(risk_level)}.")

        self.name: str             = name.strip()
        self.duration_minutes: int = duration_minutes
        self.risk_level: RiskLevel = risk_level
        self.status: PhaseStatus   = PhaseStatus.PENDING
        self.notes: str            = notes.strip()

        self.prev: "PhaseNode | None" = None
        self.next: "PhaseNode | None" = None

    # ------------------------------------------------------------------
    # State transitions — guard against invalid progressions
    # ------------------------------------------------------------------

    def start(self) -> None:
        """Transition to IN_PROGRESS. Only valid from PENDING."""
        if self.status != PhaseStatus.PENDING:
            raise RuntimeError(
                f"Cannot start phase '{self.name}': current status is {self.status.value}."
            )
        self.status = PhaseStatus.IN_PROGRESS

    def complete(self) -> None:
        """Transition to COMPLETED. Only valid from IN_PROGRESS."""
        if self.status != PhaseStatus.IN_PROGRESS:
            raise RuntimeError(
                f"Cannot complete phase '{self.name}': current status is {self.status.value}."
            )
        self.status = PhaseStatus.COMPLETED

    def abort(self) -> None:
        """Transition to ABORTED. Valid from PENDING or IN_PROGRESS."""
        if self.status not in (PhaseStatus.PENDING, PhaseStatus.IN_PROGRESS):
            raise RuntimeError(
                f"Cannot abort phase '{self.name}': current status is {self.status.value}."
            )
        self.status = PhaseStatus.ABORTED

    def force_abort(self) -> None:
        """Abort regardless of current status (used for mission-wide abort)."""
        if self.status not in (PhaseStatus.COMPLETED, PhaseStatus.ABORTED):
            self.status = PhaseStatus.ABORTED

    # ------------------------------------------------------------------
    # Representation
    # ------------------------------------------------------------------

    def summary(self) -> str:
        return (
            f"{self.name} | {self.status.value} | "
            f"{self.duration_minutes} min | Risk: {self.risk_level.value}"
        )

    def __str__(self) -> str:
        return self.summary()

    def __repr__(self) -> str:
        return f"PhaseNode(name={self.name!r}, status={self.status.value!r})"

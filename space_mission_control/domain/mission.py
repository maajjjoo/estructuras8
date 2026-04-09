"""
mission.py
Domain facade for a space mission.
Coordinates the MissionTimeline and exposes high-level operations to the UI.
"""

from .mission_timeline import MissionTimeline
from .phase_node import PhaseNode, PhaseStatus, RiskLevel


class Mission:
    """
    Represents a space mission with a commander and an ordered timeline of phases.
    All mutations go through this class so business rules are enforced in one place.
    """

    def __init__(self, mission_name: str, commander: str):
        if not mission_name.strip():
            raise ValueError("Mission name cannot be empty.")
        if not commander.strip():
            raise ValueError("Commander name cannot be empty.")

        self.mission_name: str         = mission_name.strip()
        self.commander: str            = commander.strip()
        self.timeline: MissionTimeline = MissionTimeline()
        self.is_active: bool           = False
        self._log: list[str]           = []

    # ------------------------------------------------------------------
    # Mission lifecycle
    # ------------------------------------------------------------------

    def launch(self) -> None:
        """
        Activate the mission and start the first phase.
        Raises RuntimeError if there are no phases defined.
        """
        if self.timeline.is_empty():
            raise RuntimeError("Cannot launch: no phases have been defined.")
        if self.is_active:
            raise RuntimeError("Mission is already active.")

        self.is_active = True
        self.timeline.current.start()
        self._record(f"Mission '{self.mission_name}' launched. Commander: {self.commander}")

    def abort_mission(self) -> None:
        """Abort the mission — force-aborts every non-finished phase."""
        for phase in self.timeline.phases_forward():
            phase.force_abort()
        self.is_active = False
        self._record("MISSION ABORTED by flight controller.")

    # ------------------------------------------------------------------
    # Phase management
    # ------------------------------------------------------------------

    def add_phase(
        self,
        name: str,
        duration_minutes: int,
        risk_level: RiskLevel = RiskLevel.LOW,
        notes: str = "",
    ) -> PhaseNode:
        """Append a new phase at the end of the timeline."""
        node = self.timeline.append_phase(name, duration_minutes, risk_level, notes)
        self._record(f"Phase added: '{name}' [{risk_level.value}] {duration_minutes} min")
        return node

    def insert_contingency(
        self,
        after_name: str,
        name: str,
        duration_minutes: int,
        risk_level: RiskLevel = RiskLevel.CRITICAL,
        notes: str = "",
    ) -> PhaseNode:
        """Insert an emergency contingency phase immediately after 'after_name'."""
        node = self.timeline.insert_after(after_name, name, duration_minutes, risk_level, notes)
        self._record(
            f"Contingency '{name}' [{risk_level.value}] inserted after '{after_name}'"
        )
        return node

    def remove_phase(self, name: str) -> PhaseNode:
        """Remove a phase by name with automatic neighbor relinking."""
        node = self.timeline.remove_phase(name)
        self._record(f"Phase removed: '{name}'")
        return node

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def advance_phase(self) -> PhaseNode | None:
        """
        Complete the current phase and start the next one.
        If already at the last phase, it is completed and mission ends.
        """
        current = self.timeline.current
        if current is None:
            return None

        current.complete()
        self._record(f"Phase completed: '{current.name}'")

        next_phase = self.timeline.advance()
        if next_phase is not current:
            next_phase.start()
            self._record(f"Phase started: '{next_phase.name}'")
        else:
            # We were already at the last phase
            self.is_active = False
            self._record("All phases completed. Mission concluded.")

        return self.timeline.current

    def rollback_phase(self) -> PhaseNode | None:
        """
        Move back to the previous phase for review.
        Does not change any phase status — read-only navigation.
        """
        prev = self.timeline.rollback()
        if prev:
            self._record(f"Navigation rolled back to: '{prev.name}'")
        return prev

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def current_phase(self) -> PhaseNode | None:
        return self.timeline.current

    def all_phases_forward(self) -> list[PhaseNode]:
        return self.timeline.phases_forward()

    def all_phases_backward(self) -> list[PhaseNode]:
        return self.timeline.phases_backward()

    def total_duration(self) -> int:
        return self.timeline.total_duration()

    def phase_count(self) -> int:
        return self.timeline.size()

    def get_log(self) -> list[str]:
        """Return a copy of the flight log (read-only)."""
        return list(self._log)

    def last_log_entry(self) -> str | None:
        """Return the most recent log entry, or None if empty."""
        return self._log[-1] if self._log else None

    # ------------------------------------------------------------------
    # Private
    # ------------------------------------------------------------------

    def _record(self, message: str) -> None:
        self._log.append(message)

    def __str__(self) -> str:
        status = "ACTIVE" if self.is_active else "STANDBY"
        return (
            f"Mission: {self.mission_name} | "
            f"Commander: {self.commander} | "
            f"Phases: {self.phase_count()} | "
            f"Status: {status}"
        )

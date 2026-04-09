"""
mission_timeline.py
Doubly linked list managing the ordered phases of a space mission.
"""

from .phase_node import PhaseNode, RiskLevel


class MissionTimeline:
    """
    Doubly linked list where each node is a PhaseNode.
    Maintains head, tail, and a 'current' pointer for active navigation.
    """

    def __init__(self):
        self.head: PhaseNode | None    = None
        self.tail: PhaseNode | None    = None
        self.current: PhaseNode | None = None
        self._size: int                = 0

    # ------------------------------------------------------------------
    # Insertion
    # ------------------------------------------------------------------

    def append_phase(
        self,
        name: str,
        duration_minutes: int,
        risk_level: RiskLevel = RiskLevel.LOW,
        notes: str = "",
    ) -> PhaseNode:
        """Append a new phase at the end of the timeline."""
        node = PhaseNode(name, duration_minutes, risk_level, notes)
        if self.tail is None:
            self.head = self.tail = node
            self.current = node
        else:
            node.prev      = self.tail
            self.tail.next = node
            self.tail      = node
        self._size += 1
        return node

    def insert_after(
        self,
        after_name: str,
        name: str,
        duration_minutes: int,
        risk_level: RiskLevel = RiskLevel.LOW,
        notes: str = "",
    ) -> PhaseNode:
        """
        Insert a new phase immediately after the phase named 'after_name'.
        Raises ValueError if the reference phase is not found.
        """
        target = self._find(after_name)
        if target is None:
            raise ValueError(f"Phase '{after_name}' not found in timeline.")

        node      = PhaseNode(name, duration_minutes, risk_level, notes)
        node.prev = target
        node.next = target.next

        if target.next:
            target.next.prev = node
        else:
            self.tail = node

        target.next = node
        self._size += 1
        return node

    # ------------------------------------------------------------------
    # Deletion
    # ------------------------------------------------------------------

    def remove_phase(self, name: str) -> PhaseNode:
        """
        Remove the phase with the given name and auto-relink its neighbors.
        Raises ValueError if not found.
        """
        node = self._find(name)
        if node is None:
            raise ValueError(f"Phase '{name}' not found in timeline.")

        if node.prev:
            node.prev.next = node.next
        else:
            self.head = node.next

        if node.next:
            node.next.prev = node.prev
        else:
            self.tail = node.prev

        # Keep current pointer valid
        if self.current is node:
            self.current = node.next or node.prev

        node.prev = node.next = None
        self._size -= 1
        return node

    # ------------------------------------------------------------------
    # Navigation
    # ------------------------------------------------------------------

    def advance(self) -> PhaseNode | None:
        """Move current pointer to the next phase. Returns new current."""
        if self.current and self.current.next:
            self.current = self.current.next
        return self.current

    def rollback(self) -> PhaseNode | None:
        """Move current pointer to the previous phase. Returns new current."""
        if self.current and self.current.prev:
            self.current = self.current.prev
        return self.current

    def reset(self) -> None:
        """Reset current pointer to the first phase."""
        self.current = self.head

    # ------------------------------------------------------------------
    # Traversal
    # ------------------------------------------------------------------

    def phases_forward(self) -> list[PhaseNode]:
        """Return all phases ordered from head to tail."""
        result, node = [], self.head
        while node:
            result.append(node)
            node = node.next
        return result

    def phases_backward(self) -> list[PhaseNode]:
        """Return all phases ordered from tail to head."""
        result, node = [], self.tail
        while node:
            result.append(node)
            node = node.prev
        return result

    # ------------------------------------------------------------------
    # Queries
    # ------------------------------------------------------------------

    def size(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def total_duration(self) -> int:
        """Sum of all phase durations in minutes."""
        return sum(p.duration_minutes for p in self.phases_forward())

    # ------------------------------------------------------------------
    # Private helpers
    # ------------------------------------------------------------------

    def _find(self, name: str) -> PhaseNode | None:
        """Case-insensitive search by phase name."""
        node = self.head
        while node:
            if node.name.lower() == name.strip().lower():
                return node
            node = node.next
        return None

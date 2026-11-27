from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any, Dict, List, Optional

@dataclass(frozen=True)
class LockedNodeState:
    node_letter: str
    round_index: int
    payload_hash: str
    git_commit_sha: str
    candidate_value: Any

class AlefbetNodeInterface(ABC):
    @abstractmethod
    def solve_isolated(self, problem_statement: str, neighbor_context: Optional[Dict[str, Any]] = None) -> LockedNodeState:
        pass

class CryptoLockerInterface(ABC):
    @abstractmethod
    def lock_state(self, node_letter: str, raw_output: Dict[str, Any]) -> str:
        pass
    @abstractmethod
    def verify_integrity(self, state: LockedNodeState) -> bool:
        pass

class CheckerUnitInterface(ABC):
    @abstractmethod
    def evaluate_ring(self, locked_states: List[LockedNodeState]) -> Dict[str, Any]:
        pass

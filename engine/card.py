from enum import Enum
from dataclasses import dataclass

class State(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    MATCHED = "matched"


@dataclass
class Card:
    row: int
    col: int
    state: State
    symbol_id: int
    symbol_path: str

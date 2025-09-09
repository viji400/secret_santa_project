from dataclasses import dataclass

@dataclass(frozen=True)
class Employee:
    name: str
    email: str
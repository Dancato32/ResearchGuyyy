
from dataclasses import dataclass, field


@dataclass
class ResearchState:

    topic: str

    questions: list = field(default_factory=list)

    results: list = field(default_factory=list)

    report: str = ""

    status: str = "not_started"

    searches_completed: int = 0

    errors: list = field(default_factory=list)

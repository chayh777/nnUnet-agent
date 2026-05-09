from dataclasses import dataclass


@dataclass(slots=True)
class ExecutionResult:
    command: str
    exit_code: int
    stdout: str
    stderr: str
    duration_sec: float | None = None

    @property
    def ok(self) -> bool:
        return self.exit_code == 0

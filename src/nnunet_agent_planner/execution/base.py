from abc import ABC, abstractmethod
from os import PathLike
from typing import Mapping

from nnunet_agent_planner.execution.result import ExecutionResult

PathArgument = str | PathLike[str]


class Executor(ABC):
    @abstractmethod
    def run(
        self,
        command: str,
        timeout: float | None = None,
        cwd: PathArgument | None = None,
        env: Mapping[str, str] | None = None,
    ) -> ExecutionResult:
        """Execute a command and return its result."""

    @abstractmethod
    def upload(self, source: PathArgument, destination: PathArgument) -> None:
        """Upload a file to the executor environment."""

    @abstractmethod
    def download(self, source: PathArgument, destination: PathArgument) -> None:
        """Download a file from the executor environment."""

    @abstractmethod
    def exists(self, path: PathArgument) -> bool:
        """Return whether a path exists in the executor environment."""

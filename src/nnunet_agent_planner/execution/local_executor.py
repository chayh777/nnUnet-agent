from dataclasses import dataclass
from typing import Mapping

from nnunet_agent_planner.execution.base import Executor, PathArgument
from nnunet_agent_planner.execution.result import ExecutionResult


@dataclass(slots=True)
class LocalExecutor(Executor):
    """Stage 1 placeholder local backend for future on-machine execution.

    This skeleton exists to keep the executor surface aligned across planned
    backends. It is not a functional local runner yet.
    """

    def run(
        self,
        command: str,
        timeout: float | None = None,
        cwd: PathArgument | None = None,
        env: Mapping[str, str] | None = None,
    ) -> ExecutionResult:
        """Stage 1 placeholder that does not execute local commands yet."""
        raise NotImplementedError

    def upload(self, source: PathArgument, destination: PathArgument) -> None:
        """Stage 1 placeholder that does not copy files yet."""
        raise NotImplementedError

    def download(self, source: PathArgument, destination: PathArgument) -> None:
        """Stage 1 placeholder that does not retrieve files yet."""
        raise NotImplementedError

    def exists(self, path: PathArgument) -> bool:
        """Stage 1 placeholder that does not check local paths yet."""
        raise NotImplementedError

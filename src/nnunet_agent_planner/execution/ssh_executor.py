from dataclasses import dataclass
from typing import Mapping

from nnunet_agent_planner.execution.base import Executor, PathArgument
from nnunet_agent_planner.execution.result import ExecutionResult


@dataclass(slots=True)
class SSHExecutor(Executor):
    """Stage 1 placeholder SSH backend for future remote execution support.

    This scaffold stores connection settings only. Command execution and file
    transfer methods are intentionally not implemented yet.
    """

    host: str
    user: str
    port: int = 22

    def run(
        self,
        command: str,
        timeout: float | None = None,
        cwd: PathArgument | None = None,
        env: Mapping[str, str] | None = None,
    ) -> ExecutionResult:
        """Stage 1 placeholder that does not execute remote commands yet."""
        raise NotImplementedError

    def upload(self, source: PathArgument, destination: PathArgument) -> None:
        """Stage 1 placeholder that does not upload files yet."""
        raise NotImplementedError

    def download(self, source: PathArgument, destination: PathArgument) -> None:
        """Stage 1 placeholder that does not download files yet."""
        raise NotImplementedError

    def exists(self, path: PathArgument) -> bool:
        """Stage 1 placeholder that does not check remote paths yet."""
        raise NotImplementedError

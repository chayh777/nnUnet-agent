from abc import ABC
from inspect import signature

from nnunet_agent_planner.execution.base import Executor
from nnunet_agent_planner.execution.result import ExecutionResult


def test_executor_run_signature_matches_contract():
    run_signature = signature(Executor.run)
    params = tuple(run_signature.parameters)

    assert params == ("self", "command", "timeout", "cwd", "env")
    assert run_signature.return_annotation is ExecutionResult


def test_executor_is_abstract_base_with_required_methods():
    assert issubclass(Executor, ABC)

    for method_name in ("run", "upload", "download", "exists"):
        method = getattr(Executor, method_name)
        assert getattr(method, "__isabstractmethod__", False) is True

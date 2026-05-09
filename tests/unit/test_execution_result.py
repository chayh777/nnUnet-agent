from nnunet_agent_planner.execution.result import ExecutionResult


def test_execution_result_ok_property():
    result = ExecutionResult(
        command="echo ok",
        exit_code=0,
        stdout="ok\n",
        stderr="",
        duration_sec=0.2,
    )

    assert result.ok is True

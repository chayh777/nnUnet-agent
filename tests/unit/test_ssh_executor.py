import pytest

from nnunet_agent_planner.execution.ssh_executor import SSHExecutor


def test_ssh_executor_stores_connection_fields():
    executor = SSHExecutor(host="gpu.example.com", user="researcher", port=2222)

    assert executor.host == "gpu.example.com"
    assert executor.user == "researcher"
    assert executor.port == 2222


def test_ssh_executor_run_is_stage1_placeholder():
    executor = SSHExecutor(host="gpu.example.com", user="researcher")

    with pytest.raises(NotImplementedError):
        executor.run("nnUNetv2_plan_and_preprocess")

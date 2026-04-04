from jarvis.orchestrator import JarvisOrchestrator
from jarvis.services.model_client import ModelClient
from jarvis.services.storage import Storage


def build_orchestrator(tmp_path):
    storage = Storage(str(tmp_path / "test.db"))
    return JarvisOrchestrator(storage, ModelClient("local", "test-model"))


def test_task_flow(tmp_path):
    orch = build_orchestrator(tmp_path)
    added = orch.handle("task add Write deployment checklist")
    assert added.agent == "task-manager"
    assert "Added task" in added.message

    listed = orch.handle("task list")
    assert "Write deployment checklist" in listed.message


def test_devops_routing(tmp_path):
    orch = build_orchestrator(tmp_path)
    result = orch.handle("Need help with kubernetes incident")
    assert result.agent == "devops"
    assert "DevOps Plan" in result.message

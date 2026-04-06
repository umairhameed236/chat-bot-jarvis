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


def test_system_control_routing(tmp_path):
    orch = build_orchestrator(tmp_path)
    result = orch.handle("open youtube in chrome")
    assert result.agent == "system-control"


def test_startup_briefing_includes_tips(tmp_path):
    orch = build_orchestrator(tmp_path)
    orch.handle("task add Prepare weekly report")
    briefing = orch.startup_briefing()
    assert "Startup briefing:" in briefing
    assert "Recent tasks:" in briefing
    assert "Motivation tip:" in briefing
    assert "Health tip:" in briefing


def test_realtime_agent(tmp_path):
    orch = build_orchestrator(tmp_path)
    result = orch.handle("what is current time and location")
    assert result.agent == "realtime"
    assert "Date/Time:" in result.message


def test_startup_actions_has_music():
    storage = Storage(":memory:")
    orch = JarvisOrchestrator(storage, ModelClient("local", "test-model"))
    actions = orch.startup_actions(play_music=True)
    assert any("linkin park" in a for a in actions)

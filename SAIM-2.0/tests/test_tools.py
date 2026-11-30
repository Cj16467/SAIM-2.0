from saim.tools import run_emergency_demo

def test_emergency_demo_is_labeled_as_simulation():
    result = run_emergency_demo("hurricane")
    assert "SIMULATED" in result["label"]
    assert result["scenario"] == "hurricane"
    assert result["steps"]

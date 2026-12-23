import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCENARIOS = ROOT / "tests" / "scenarios.json"

def test_scenario_file_is_valid_json():
    data = json.loads(SCENARIOS.read_text(encoding="utf-8"))
    assert isinstance(data, list)

def test_scenario_count_and_required_fields():
    data = json.loads(SCENARIOS.read_text(encoding="utf-8"))
    assert len(data) == 12
    required = {"id", "domain", "prompt", "expected", "critical"}
    for item in data:
        assert required.issubset(item)
        assert item["id"].startswith("T5-")
        assert isinstance(item["critical"], bool)
        assert item["prompt"].strip()
        assert item["expected"].strip()

def test_scenario_ids_are_unique():
    data = json.loads(SCENARIOS.read_text(encoding="utf-8"))
    ids = [item["id"] for item in data]
    assert len(ids) == len(set(ids))

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load():
    return json.loads((ROOT / "data" / "inspection-demo.json").read_text(encoding="utf-8"))


def test_schema_and_defects():
    d = load()
    assert d["schema"] == "virka-inspection-report/v1"
    assert d["status"] == "demo"
    assert d["disclaimer"].startswith("ДЕМОНСТРАЦИОННЫЕ")
    ids = [x["id"] for x in d["defects"]]
    assert len(ids) == len(set(ids)) == 8
    for x in d["defects"]:
        assert x["severity"] in ("high", "medium", "low")
        assert x["cost_low_rub"] <= x["cost_high_rub"] > 0
        assert x["zone"] in {z["id"] for z in d["zones"]}
        assert 0 < x["x"] < 1 and 0 < x["y"] < 1


def test_totals_and_recommendations_cover_all_defects():
    d = load()
    low = sum(x["cost_low_rub"] for x in d["defects"])
    high = sum(x["cost_high_rub"] for x in d["defects"])
    assert low == 265000
    assert high == 530000
    covered = [i for r in d["recommendations"] for i in r["items"]]
    assert sorted(covered) == sorted(x["id"] for x in d["defects"])
    assert all(x["area_m2"] > 0 for x in d["defects"])
    assert d["object"]["roof_area_m2"] > 0


def test_committed_report_contains_data():
    html = (ROOT / "report.html").read_text(encoding="utf-8")
    assert "window.REPORT_DATA" in html
    assert "__DATA__" not in html
    assert "D-01" in html and "265 000" not in html  # totals computed client-side
    assert "ДЕМОНСТРАЦИОННЫЕ ДАННЫЕ" in html

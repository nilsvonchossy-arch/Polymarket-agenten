"""Rauchtest: Paketstruktur, Agenten und Skills sind vorhanden."""
from pathlib import Path
import importlib

ROOT = Path(__file__).resolve().parents[1]

AGENTEN = ["daten", "forensik", "scout", "kalibrierung", "fairvalue", "forecaster", "skeptiker", "chronist"]
SKILLS = ["polymarket-api", "wallet-xray", "edge-check", "forecast-protokoll", "uebergabe"]


def test_pakete_importierbar():
    for name in ["src", "src.collect", "src.forensik", "src.pricing", "src.paper"]:
        importlib.import_module(name)


def test_agenten_vorhanden():
    for name in AGENTEN:
        text = (ROOT / ".claude" / "agents" / f"{name}.md").read_text(encoding="utf-8")
        assert text.startswith("---\n") and f"name: {name}\n" in text


def test_skills_vorhanden():
    for name in SKILLS:
        text = (ROOT / ".claude" / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert text.startswith("---\n") and f"name: {name}\n" in text


def test_bot_xray_vendored():
    v = ROOT / "vendor" / "bot-x-ray"
    assert (v / "LICENSE").exists() and (v / "NOTICE").exists()
    assert (v / "scripts" / "mcp.js").exists()

"""The agent skill script in skill/eu-ai-act-checklist must match the library."""

from __future__ import annotations

import importlib.util
import itertools
import json
from pathlib import Path
from types import ModuleType

import pytest

from eu_ai_act_checklist import ChecklistError, assess, load_answers, render

SCRIPT = Path(__file__).parents[1] / "skill" / "eu-ai-act-checklist" / "scripts" / "assess.py"


def _load_script() -> ModuleType:
    spec = importlib.util.spec_from_file_location("skill_assess", SCRIPT)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


skill = _load_script()

BOOLS = ("annex_i_safety_component", "art6_3_exception", "profiling", "gpai")
AREAS = (None, "employment", "education")
FLAGS = ("interacts_with_persons", "generates_synthetic_content", "deepfake")


def _cases() -> list[dict[str, object]]:
    cases: list[dict[str, object]] = []
    for role in ("provider", "deployer"):
        for area, bools, flags in itertools.product(
            AREAS, itertools.product((False, True), repeat=len(BOOLS)), (False, True)
        ):
            case: dict[str, object] = {"role": role, **dict(zip(BOOLS, bools, strict=True))}
            if area:
                case["annex_iii_area"] = area
            for flag in FLAGS:
                case[flag] = flags
            case["emotion_or_biometric_categorisation"] = flags
            cases.append(case)
    cases += [
        {"role": "provider", "art5": ["a"]},
        {"role": "deployer", "art5": ["ba", "a"]},
        {"role": "provider", "art5": ["bb"]},
    ]
    return cases


@pytest.mark.parametrize("case", _cases())
def test_script_matches_library(case: dict[str, object]) -> None:
    expected = json.loads(render(assess(load_answers(json.dumps(case))), fmt="json"))
    actual = skill.assess(skill.load_answers(json.dumps(case)))
    assert actual["category"] == expected["category"]
    assert actual["notes"] == expected["notes"]
    assert actual["obligations"] == expected["obligations"]


@pytest.mark.parametrize(
    "text",
    [
        '{"role": "x"}',
        "[]",
        "not json",
        '{"role": "provider", "bogus": 1}',
        '{"role": "provider", "art5": ["z"]}',
    ],
)
def test_script_rejects_what_library_rejects(text: str) -> None:
    with pytest.raises(ChecklistError):
        load_answers(text)
    with pytest.raises(skill.InputError):
        skill.load_answers(text)


def test_cli_markdown_has_notice(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    answers = tmp_path / "a.json"
    answers.write_text('{"role": "deployer", "deepfake": true}', encoding="utf-8")
    assert skill.main([str(answers)]) == 0
    out = capsys.readouterr().out
    assert "This is not legal advice" in out
    assert "Art. 50(4)" in out
    assert skill.main([str(tmp_path / "missing.json")]) == 2

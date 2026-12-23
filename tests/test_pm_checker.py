"""Tests for the PM flake8 rules."""

import ast
import subprocess
import sys

from pm_flake8_checker import PMChecker


def runChecker(src: str, filename: str = "app/demo.py"):
    """Parse src and return [(code, line, message)] from the PM checker."""
    tree = ast.parse(src)
    checker = PMChecker(tree, filename, lines=src.splitlines(True))
    return [(text.split(" ", 1)[0], line, text) for line, _col, text, _cls in checker.run()]


def codesOf(src: str, filename: str = "app/demo.py") -> list[str]:
    return [code for code, _line, _msg in runChecker(src, filename)]


# PM101: routes need operation_id and docstring


def test_pm101_missingOperationId():
    src = '@router.get("/x")\ndef getX():\n    """Doc."""\n    return 1\n'
    assert "PM101" in codesOf(src)


def test_pm101_emptyOperationId():
    src = '@app.post("/x", operation_id="")\ndef postX():\n    """Doc."""\n    return 1\n'
    assert "PM101" in codesOf(src)


def test_pm101_missingDocstring():
    src = '@app.post("/x", operation_id="demoPostX")\ndef postX():\n    return 1\n'
    assert "PM101" in codesOf(src)


def test_pm101_goodRouteClean():
    src = '@router.get("/x", operation_id="demoGetX")\ndef getX():\n    """Doc."""\n    return 1\n'
    assert codesOf(src) == []


def test_pm101_nonRouteNotFlagged():
    src = "def helper():\n    return 1\n"
    assert "PM101" not in codesOf(src)


def test_pm101_asyncRouteChecked():
    src = '@router.post("/x", operation_id="demoPostX")\nasync def postX():\n    return 1\n'
    assert "PM101" in codesOf(src)


# PM102: no pydantic BaseModel


def test_pm102_baseModelFlagged():
    src = "from pydantic import BaseModel\nclass Foo(BaseModel):\n    x: int\n"
    assert "PM102" in codesOf(src)


def test_pm102_qualifiedBaseModelFlagged():
    src = "import pydantic\nclass Foo(pydantic.BaseModel):\n    x: int\n"
    assert "PM102" in codesOf(src)


def test_pm102_dataclassClean():
    src = "@dataclass\nclass Foo:\n    x: int = 0\n"
    assert codesOf(src) == []


# PM103: _Session only inside app/data/model/


def test_pm103_sessionOutsideModelLayer():
    src = "def f():\n    with _Session() as s:\n        return s\n"
    assert "PM103" in codesOf(src, "app/drama/x.py")


def test_pm103_sessionInsideModelLayer():
    src = "def f():\n    with _Session() as s:\n        return s\n"
    assert codesOf(src, "app/data/model/vchannel.py") == []


# PM302: log and exception messages in English


def test_pm302_chineseLog():
    src = 'logger.info("任务已创建")\n'
    assert "PM302" in codesOf(src)


def test_pm302_chineseLogFstring():
    src = 'logger.error(f"加载失败: {name}")\n'
    assert "PM302" in codesOf(src)


def test_pm302_chineseRaise():
    src = 'raise BadRequestException("CP id 已存在")\n'
    assert "PM302" in codesOf(src)


def test_pm302_chineseRaiseFstring():
    src = 'raise FileNotFoundError(f"脚本不存在: {p}")\n'
    assert "PM302" in codesOf(src)


def test_pm302_englishClean():
    src = 'logger.info("task created: %s", name)\nraise ValueError("bad input")\nx = 1  # fine\n'
    assert codesOf(src) == []


def test_pm302_chineseDocstringAllowed():
    src = 'def f():\n    """中文 docstring 不在 PM302 范围。"""\n    return 1\n'
    assert "PM302" not in codesOf(src)


# flake8 discovers the plugin via the flake8.extension entry point


def test_flake8SelectsPmRules(tmp_path):
    bad = tmp_path / "bad.py"
    bad.write_text('@router.get("/x")\ndef getX():\n    """Doc."""\n    return 1\n', encoding="utf-8")
    proc = subprocess.run(
        [sys.executable, "-m", "flake8", "--select=PM", str(bad)],
        capture_output=True,
        text=True,
        cwd=tmp_path,
    )
    assert proc.returncode == 1, proc.stdout + proc.stderr
    assert "PM101" in proc.stdout

    good = tmp_path / "good.py"
    good.write_text(
        '@router.get("/x", operation_id="demoGetX")\ndef getX():\n    """Doc."""\n    return 1\n',
        encoding="utf-8",
    )
    proc = subprocess.run(
        [sys.executable, "-m", "flake8", "--select=PM", str(good)],
        capture_output=True,
        text=True,
        cwd=tmp_path,
    )
    assert proc.returncode == 0, proc.stdout + proc.stderr

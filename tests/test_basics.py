"""Basic tests for diffbro package."""

import subprocess


def test_imports():
    """Test that main modules can be imported."""
    from py_diffbro.modules import constants
    from py_diffbro.modules import app_types
    from py_diffbro.modules import cmd
    from py_diffbro.modules import git


def test_programming_file_extensions():
    """Test that PROGRAMMING_FILE_EXTENSIONS is defined and non-empty."""
    from py_diffbro.modules.constants import PROGRAMMING_FILE_EXTENSIONS

    assert isinstance(PROGRAMMING_FILE_EXTENSIONS, list)
    assert len(PROGRAMMING_FILE_EXTENSIONS) > 0
    assert ".py" in PROGRAMMING_FILE_EXTENSIONS
    assert ".js" in PROGRAMMING_FILE_EXTENSIONS
    assert ".ts" in PROGRAMMING_FILE_EXTENSIONS


def test_bro_mode_enum():
    """Test that BroMode enum has expected values."""
    from py_diffbro.modules.app_types import BroMode

    assert BroMode.CHILL.value == "chill"
    assert BroMode.MID.value == "mid"
    assert BroMode.CHAD.value == "chad"


def test_detailed_description():
    """Test that DETAILED_DIFFBRO_DESCRIPTION is defined."""
    from py_diffbro.modules.constants import DETAILED_DIFFBRO_DESCRIPTION

    assert isinstance(DETAILED_DIFFBRO_DESCRIPTION, str)
    assert "OPENAI_API_KEY" in DETAILED_DIFFBRO_DESCRIPTION


def test_cli_help():
    """Test that the CLI --help command works."""
    result = subprocess.run(
        ["diffbro", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0
    assert "Diffbro" in result.stdout
    assert "--chill" in result.stdout
    assert "--chad" in result.stdout

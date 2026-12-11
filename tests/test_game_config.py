# Installed modules
from typing import Any
import pytest
import re

# Local modules
from src.parsing import parse_game_config
from src.validation import GameConfig
from src.exceptions import PacManError

VALID_CONFIG: dict[str, Any] = {
    "highscore_file_name": "highscores.json",
    "lives": 3,
    "total_levels": 9,
    "total_pacgum": 42,
    "pacgum_points": 10,
    "super_pacgum_points": 50,
    "ghost_points": 200,
    "retro_shader": "on",
}


@pytest.fixture
def valid_config() -> dict[str, Any]:
    """Fresh copy per test, so mutating it never leaks."""
    return dict(VALID_CONFIG)


class TestHighscorePath:
    """Validation of ``GameConfig.highscore_file_name``."""

    @staticmethod
    def parse(cfg: dict[str, Any], path: object) -> GameConfig:
        return parse_game_config({**cfg, "highscore_file_name": path})

    @pytest.mark.parametrize("path", [
        "highscores.json",
        "a.json",                    # 1-char stem
        "HIGH_score-1.json",
        "score.v2.json",             # dots in stem
        "a..json",
        "ünï.json",                  # unicode
        "" + "x" * 200 + ".json",    # long name
    ])
    def test_valid(self, valid_config: dict[str, Any], path: str) -> None:
        assert self.parse(valid_config, path).highscore_file_name == path

    @pytest.mark.parametrize("path, msg", [
        # extension
        ("", "must end in '.json'"),
        ("score", "must end in '.json'"),
        ("score.jso", "must end in '.json'"),
        ("score.JSON", "must end in '.json'"),     # case-sensitive
        ("score.json.bak", "must end in '.json'"),
        ("score.json ", "must end in '.json'"),    # trailing space
        # empty stem
        (".json", "name is empty"),
        # space in the file name
        ("my score.json", "invalid space"),
        (" a.json", "invalid space"),
        ("a .json", "invalid space"),
        # absolute or '..'
        ("/a.json", "relative and cannot contain"),
        ("../a.json", "relative and cannot contain"),
        ("x/../a.json", "relative and cannot contain"),
        # directories are not allowed
        ("data/a.json", "must be a file name only"),
        ("other/a.json", "must be a file name only"),
        ("database/a.json", "must be a file name only"),
        ("a/b.json", "must be a file name only"),
    ])
    def test_rejected(self, valid_config: dict[str, Any],
                      path: str, msg: str) -> None:
        with pytest.raises(PacManError, match=re.escape(msg)):
            self.parse(valid_config, path)

    @pytest.mark.parametrize("path", [123, None, ["a.json"], {}, 1.5])
    def test_not_a_string(self, valid_config: dict[str, Any],
                          path: object) -> None:
        with pytest.raises(PacManError, match="'highscore_file_name'"):
            self.parse(valid_config, path)


class TestConfigLoading:
    """Whole-config behavior: defaults, partial input, unknown keys."""

    def test_valid(self, valid_config: dict[str, Any]) -> None:
        cfg = parse_game_config(valid_config)
        assert cfg.model_dump() == {**VALID_CONFIG, "retro_shader": True}

    def test_empty_uses_defaults(self) -> None:
        cfg = parse_game_config({})
        assert cfg.lives == 3
        assert cfg.highscore_file_name == "highscores.json"

    def test_partial_keeps_other_defaults(self) -> None:
        cfg = parse_game_config({"lives": 5})
        assert cfg.lives == 5
        assert cfg.total_pacgum == 42

    def test_unknown_keys_ignored(self, valid_config: dict[str, Any]) -> None:
        parse_game_config({**valid_config, "foo": "bar"})  # must not raise


class TestRetroShader:

    @pytest.mark.parametrize("raw, expected", [("on", True), ("off", False)])
    def test_accepted(self, valid_config: dict[str, Any],
                      raw: str, expected: bool) -> None:
        cfg = parse_game_config({**valid_config, "retro_shader": raw})
        assert cfg.retro_shader is expected

    @pytest.mark.parametrize("value", ["yes", "ON", "", True, None, 1])
    def test_rejected(self, valid_config: dict[str, Any], value: Any) -> None:
        with pytest.raises(PacManError, match="Incorrect mode"):
            parse_game_config({**valid_config, "retro_shader": value})


class TestLives:

    @pytest.mark.parametrize("value", [1, 10])
    def test_bounds_accepted(self, valid_config: dict[str, Any],
                             value: Any) -> None:
        assert parse_game_config({**valid_config, "lives": value}).lives \
            == value

    @pytest.mark.parametrize("value", [0, -1, 101, "abc", 3.5])
    def test_rejected(self, valid_config: dict[str, Any], value: Any) -> None:
        with pytest.raises(PacManError, match="'lives'"):
            parse_game_config({**valid_config, "lives": value})

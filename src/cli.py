# Built-in modules
from argparse import ArgumentError
from sys import stderr

from .backend import DevLog

# Local moodules
from .exceptions import PacManError
from .frontend import App
from .parsing import load_arguments, load_json, parse_game_config

ERROR = "------ERROR FOUND------"
RED = "\033[0;31m"
RESET = "\033[0m"


def main() -> None:
    try:
        run_program()
    except (PacManError, ArgumentError) as e:
        message = f"{ERROR}\n{e}"
        if stderr.isatty():
            message = f"{RED}{message}{RESET}"
        print(message, file=stderr)


def run_program() -> None:
    """Load arguments, create a GameConfig model and run the app"""
    devlog = DevLog()

    args = load_arguments()
    config = parse_game_config(load_json(args.file, devlog))

    App(config, devlog).run()

<p align="center">
    <img src="assets/readme/Logo.png" width="60%" alt="A_Maze_Ing">
</p>
<h3 align="center">
  <em>Ghosts! More ghosts!.</em>
</h3>

---

<!-- <div align="center">
  <img src="https://img.shields.io/badge/SCORE-125-%235CB338?style=for-the-badge&logo=42&logoColor=white"/>
  <img src="https://img.shields.io/badge/Bonus-100%25-green?style=for-the-badge&logo=starship&logoColor=white"/>
  <img src="https://img.shields.io/badge/COMPLETED-02/11/2026-%23007ACC?style=for-the-badge&logo=calendar&logoColor=white"/>
</div> -->

## ⚠️ Disclaimer
- **Full Portfolio:** This repository focuses on this specific project. You can find my entire
42 curriculum 👉 [here](https://github.com/martinnsanzz/42-Curriculum).
- **Subject Rules:** I strictly follow the rules regarding 42 subjects; I cannot share the PDFs,
but I explain the concepts in this README.
- **Archive State:** The code is preserved exactly as it was during evaluation (graded state).
I do not update it, so you can see my progress and mistakes from that time.
- **Academic Integrity:** I encourage you to try the project yourself first. Use this repo only
as a reference, not for copy-pasting. Be patient, you will succeed.
- **Group Project:** This project was composed in a team by [Daniel](https://github.com/Danitell0)

<!-- *This project has been created as part of the 42 curriculum by masanz-s and danmorei*

[Martin GitHub](https://github.com/martinnsanzz) \ [Daniel Github](https://github.com/Danitell0) -->

<!-- # Pac-Man
*Ghosts! More ghosts!* -->

## 📂 Description
**Pac-Man** is a Python remake of the classic arcade game, built as part of the 42 curriculum at Codam. You guide Pac-Man through a maze, eat
every pac-gum, and avoid the ghosts, across several levels with a highscores table.

### Goal
The goal of the project is to build a complete, playable game from scratch in Python, applying
what we learned about game loops, object-oriented design, input handling, configuration, testing
and packaging. The result should run from the command line with a single command, be configurable
without touching the code, and be distributable as a standalone app.

### Overview
- **Gameplay:** classic Pac-Man rules with levels, lives, pac-gums, super pac-gums, fruits and ghosts that can be eaten for points.
- **Generated mazes:** levels are created with the **Mazegen** library, which provides the
  maze-generation algorithm.
- **Configurable:** lives, points, number of levels, highscore file and the retro shader are set in
  `config.json`, and validated with **Pydantic** (see [Parameters](#parameters)).
- **Graphics and input:** built with **Pygame-ce**, with an optional retro (CRT) shader.
- **Highscores:** a persistent top-10 table, stored per user and reset from inside the game.
- **Cheat codes:** a set of codes for testing and fun (see [Cheat Codes](#cheat-codes-1)).
- **Quality:** typed code checked with `flake8` and `mypy --strict`, a `pytest` test suite, and a
  GitHub Actions CI on every pull request.
- **Packaging:** standalone builds for **macOS, Linux and Windows** made with PyInstaller, built
  by a GitHub Actions workflow from the same commit.

>This is an unofficial, non-commercial fan project made for educational purposes. Pac-Man is a
>trademark of Bandai Namco.

### How To Play

Guide Pac-Man through each maze, eat every pac-gum and fruit, and avoid the ghosts. Clear all the levels
to win, and try to get your name on the highscores table.

#### Game Goal
- Eat all the **pac-gums** in the maze to complete the level.
- Eat a **super pac-gum** to turn the tables for a short time and eat the ghosts.
- Eat the **fruit** of each level for extra points.
- You start with a number of **lives** (3 by default). Touching a ghost costs one life, and
  you lose when none are left.
- Your score is saved in the highscores table (see [Highscores](#highscores)).

#### Scoring
| Item | Points (default) |
|---|---|
| Pac-gum | 10 |
| Super pac-gum | 50 |
| Fruit | Depends on level |
| Ghost | 200 |

The values, the number of lives and the number of levels can be changed in `config.json`
(see [Parameters](#parameters)).

#### Controls
| Action | Keys |
|---|---|
| Move | Arrow keys / `WASD` |
| Select / Go back | `Enter` |
| Pause / Resume | `Esc` |

#### Cheat codes
Cheats are for testing and for fun. On pause press `Ctrl + T` to activate the dev-log panel
and type the cheats (see [Cheat Codes](#cheat-codes-1)).

#### Highscores
- The highscores screen shows the best scores, and you can reset them with the **Reset** button.
- Run from source, they are saved in `data/`. In the packaged app, they are saved in your
  user data folder (see [Packaging](#packaging)).

## 🔷 Instructions

> **Notes:** This project uses `uv` as the package manager. Make sure it is installed, or
> the Makefile won't let you run the project. The runtime dependencies are **Pydantic**,
> **Pygame-ce** and the **Mazegen** `.whl` at the root of the project.

### Requirements
- Python **3.10 or newer**
- [`uv`](https://docs.astral.sh/uv/) installed and available in your `PATH`
- `make` (macOS and Linux; on Windows see [Windows without make](#windows-without-make))

### Installation
Install the dependencies (creates the `.venv` and syncs it with `uv.lock`):

```bash
make install
```

You don't need to run this before the other commands. `make run` calls it automatically.

### Execution
You can run the game using the command `make run` or manually
`uv run python pac-man.py config.json`. Both will launch the game in a full-size window.

The game reads its settings from `config.json`. See [Parameters](#parameters) for every
option and its accepted values.

To debug with `pdb`:

```bash
make debug
```

### Windows without make
`make` is not installed on Windows by default. Use the `uv` commands directly (PowerShell):

```powershell
uv sync
uv run python pac-man.py config.json
```

### Packaging
The game can be packaged into a standalone app with PyInstaller (configured in `pac-man.spec`).
PyInstaller **cannot cross-compile**, so each OS has to be built on that OS.

**macOS and Linux**

```bash
make package    # builds the app into dist/
make zip        # zips it as pac-man-<version>-macos.zip or pac-man-<version>-linux.zip
```

**Windows** (PowerShell)
```powershell
uv sync --group build
uv run --group build pyinstaller pac-man.spec --clean --noconfirm
Compress-Archive -Path dist\pac-man -DestinationPath pac-man-<version>-windows.zip -Force
```

**All three at once:** the GitHub Actions workflow builds and zips every OS from the same commit.
See the [Build zips](#build-zips) section for how to trigger it and download the zips.

**Running the packaged app**

| OS | Output | How to run |
|---|---|---|
| macOS | `dist/Pac-Man.app` | `open dist/Pac-Man.app` |
| Linux | `dist/pac-man/` | `./dist/pac-man/pac-man` |
| Windows | `dist\pac-man\` | `dist\pac-man\pac-man.exe` |

### Code quality
```bash
make lint           # flake8 + mypy with the required flags
make lint-strict    # flake8 + mypy --strict
uv run pytest       # run the tests
```

#### Make commands
Run `make <command>` from the project root. Running plain `make` does the same as `make run`.

| Command | What it does |
|---|---|
| `make help` | Lists the available commands |
| `make install` | Syncs the virtual environment from `uv.lock` (only installs if something is missing) |
| `make run` | Installs if needed, then runs Pac-Man with `config.json` |
| `make debug` | Same as `run`, but starts the game under `pdb` for debugging |
| `make package` | Builds the app from `pac-man.spec` into `dist/` (deletes old `build/` and `dist/` first) |
| `make zip` | Builds the package if missing, then zips it as `pac-man-<version>-macos.zip` or `pac-man-<version>-linux.zip` |
| `make lint` | Runs `flake8` and `mypy` with the required flags |
| `make lint-strict` | Runs `flake8` and `mypy --strict` |
| `make clean` | Removes caches (`.mypy_cache`, `__pycache__`, `.pytest_cache`, `.ruff_cache`), `*.pyc`, `data/`, `dist/`, `build/` and `*.zip` |
| `make fclean` | Runs `clean`, then also removes `.venv` |

**Notes**

- `install` needs [`uv`](https://docs.astral.sh/uv/). All commands check for it first.
- `package` installs the `build` dependency group (PyInstaller and Pillow) by itself.
- `zip` works on **macOS and Linux only**. On Windows it stops with a message, because the
  Windows build comes from the GitHub Actions workflow.
- The version in the zip name is read from `pyproject.toml`.
- `clean` deletes `data/`, which holds the highscores when you run from source. Highscores of the
  packaged app are stored elsewhere and are not touched.
- After `fclean`, run `deactivate` if the virtual environment is still active.

## ➕ Additional requirements
In this section additional requirements mentioned on the `subject.pdf` will be added:

### ⚒️ Configuration
The game is configured with a JSON file passed as the only command-line argument:

```bash
uv run python pac-man.py config.json
```

```json
{
    "highscore_file_name": "highscore.json",
    "lives": 3,
    "total_levels": 10,
    "total_pacgum": 42,
    "pacgum_points": 10,
    "super_pacgum_points": 50,
    "ghost_points": 200,
    "retro_shader": "on"
}
```

#### Parameters
| Key | Description | Default | Accepted values |
|---|---|---|---|
| `highscore_file_name` | File used to store the high score | `highscores.json` | File name only, ending in `.json`, non-empty, no spaces, no directories (`/`), not absolute, no `..` |
| `lives` | Starting lives | `3` | Integer, 1 to 100 |
| `total_levels` | Maximum number of levels | `10` | Integer, 1 to 100 |
| `total_pacgum` | Total number of pac-gums | `42` | Integer, 1 to 128 |
| `pacgum_points` | Points per pac-gum | `10` | Integer, 1 to 1000 |
| `super_pacgum_points` | Points per super pac-gum | `50` | Integer, 1 to 5000 |
| `ghost_points` | Points per ghost | `200` | Integer, 1 to 10000 |
| `retro_shader` | Enables the retro shader | `on` | `"on"` or `"off"` |

#### File format
- The file must have the `.json` extension and be encoded in UTF-8.
- Full-line comments are allowed: `# ...`, `// ...` and `/* ... */`.
- Multi-line `/* ... */` blocks are allowed and must be closed.
- Blank lines are ignored.

#### Missing and unknown values
- Every key is optional. A key that is absent takes its default value from the table above, so a partial file (or `{}`) is valid.
- Defaults are not checked by the validators. Only values written in the file are.
- Unknown keys are ignored.

#### Validation and errors
The file is parsed and then validated against the `GameConfig` model (Pydantic). The program stops with a `PacManError` if:

- the file cannot be opened or read, is empty, is not UTF-8, or is not valid JSON;
- a `/* */` comment is left open;
- a value is outside its accepted range or has the wrong type, or `retro_shader` is not `"on"`/`"off"`, or `highscore_filename` is invalid.

Only the first invalid field is reported, with the reason.

#### Storage
The validated values are stored in a single typed `GameConfig` object, with each key as an attribute. It is built once at startup, after validation and after defaults are filled in.

#### Missing config
If `config.json` is missing on the repository or file can't be read the program will print
a *warning message* to the dev console, and it will use **default values** instead of
finishing the program.

### 🏆 Highscores
Highscores are saved in a JSON file. Its name is set by `highscore_file_name` in the config file
(default: `highscores.json`). The file is created on the first save.

**Where the file is stored**

| How you run the game | Location |
|---|---|
| From source (`make run`) | `data/` in the project root |
| Packaged app, macOS | `~/Library/Application Support/Pac-Man/` |
| Packaged app, Linux | `~/.local/share/Pac-Man/` (or `$XDG_DATA_HOME/Pac-Man/`) |
| Packaged app, Windows | `%LOCALAPPDATA%\Pac-Man\` |

- The packaged app never writes inside its own folder, so scores survive moving, updating or
  replacing the app. Source runs always use the project's `data/` folder, wherever you launch
  the command from.
- The folder is created automatically if it doesn't exist.
- `highscore_file_name` must be a plain file name (for example `scores.json`). Paths with folders
  are rejected in the config.
- To delete the scores, use the **Reset** button on the highscores screen, or delete the file
  by hand. Deleting or uninstalling the app does **not** remove the scores in the user data
  folder. `make clean` removes `data/` (source runs only).

**Format:** a list of entries, sorted from highest to lowest score.

```json
[
    {"name": "PacMaster", "score": 1200},
    {"name": "MsPacMan", "score": 850}
]
```

**Rules:**
- Only the top 10 scores are kept
- Names: 1-10 characters, letters, digits and spaces only (can't start with a space)
- Scores: non-negative integers
- On a tie, the older score stays ranked above the new one

**Error handling:**
- Missing file -> the game starts with an empty table
- Corrupted or invalid file -> the table is emptied and a warning is printed in the dev-log
  (only the file name is shown, not the full path)
- Editing the file while on game doesn't update the table

### 🔋 Maze Generation

#### Generation
Mazes come from the `MazeGenerator` class of the `mazegen` package (the A-Maze-ing project), used by `MazeGen`:

```python
generator = MazeGenerator(19, 20, (0, 0), (1, 1), False)
generator.generate()
grid = generator.maze
```

- Size of the maze is fixed at `width=12` and `height=13`
- `generator.maze` is a 2D list of integers, indexed as `grid[row][col]`.
- Each integer describes one cell (see below). The grid is passed unchanged to `MazeRenderer`.

#### Cell encoding
Each cell value is a 4-bit mask, one bit per direction:

| Bit | Value | Direction |
|---|---|---|
| 0 | 1 | N |
| 1 | 2 | E |
| 2 | 4 | S |
| 3 | 8 | W |

Binary is read as `W S E N` (bit 3 to bit 0). A set bit means there is a wall on that side of the cell. A value of `0` has no walls and `15` is closed on all four sides.

#### Tilemap
`assets/tilemap/tilemap.png` is a 64x64 px image holding 16 tiles of 16x16 px, in a 4x4 grid. `AssetsLoader._load_tiles` slices it in reading order (left to right, top to bottom):

- `col = index % 4`, `row = index // 4`
- the tile at `index` is cut with `subsurface` and scaled x3 to 48x48 px
- `AssetsLoader.tiles[index]` is the tile for the cell value `index`

The cell value is therefore used directly as the tile index:

| Value | Binary (WSEN) | Walls | Tilemap (row, col) |
|---|---|---|---|
| 0 | 0000 | none | (0, 0) |
| 1 | 0001 | N | (0, 1) |
| 2 | 0010 | E | (0, 2) |
| 3 | 0011 | N, E | (0, 3) |
| 4 | 0100 | S | (1, 0) |
| 5 | 0101 | N, S | (1, 1) |
| 6 | 0110 | E, S | (1, 2) |
| 7 | 0111 | N, E, S | (1, 3) |
| 8 | 1000 | W | (2, 0) |
| 9 | 1001 | N, W | (2, 1) |
| 10 | 1010 | E, W | (2, 2) |
| 11 | 1011 | N, E, W | (2, 3) |
| 12 | 1100 | S, W | (3, 0) |
| 13 | 1101 | N, S, W | (3, 1) |
| 14 | 1110 | E, S, W | (3, 2) |
| 15 | 1111 | N, E, S, W | (3, 3) |

#### Rendering
`MazeRenderer` draws the grid on a surface:

1. **Layout:** the maze is centered on the surface. `start_x` and `start_y` are computed from the surface size and the maze size in tiles (`tile_px` = 48).
2. **Tiles:** each cell is blitted at `start + (col, row) * tile_px`, using `tiles[value]`.
3. **Border:** a rectangle around the whole maze, inflated by one wall thickness on each side. The thickness is `wall_px = 2 * tile_px // 16` (4 px).
4. **Junctions:** the tiles do not draw the corners where four cells meet. For every interior corner, a `2 * wall_px` square in `WALL_COLOR` (`(43, 95, 255)`) is drawn if one of the four adjacent cells has a wall bit touching that corner:
   - top-left cell: `E` or `S`
   - top-right cell: `W` or `S`
   - bottom-left cell: `N` or `E`
   - bottom-right cell: `N` or `W`

#### Level Generation
The game screen creates a `Level` object, passing it the **config** and the **current level number**.

The first level is always generated with a fixed seed (`42`), so it is identical on every run.
Every later level uses a random seed, as the subject requires.

If the `mazegen` library is not installed, the game stops with a clear error message:

    ------ERROR FOUND------
    Level can't be loaded. Missing mazegen library in 'venv'

### 🧰 Implementation

### 📐 General Software Architecture


### 🏗️ Project Management

We managed the project with **GitHub Projects**.

- **Weekly meetings:** we met every week to review progress and plan the next tasks.
- **Communication:** day-to-day communication went through WhatsApp.
- **Issues:** every task was written as an issue, split into sub-issues where needed.
- **Branches:** each issue was developed on its own branch, never on `main`.
- **Merging:** a branch was merged into `main` through a pull request, only once the issue was
  finished and `flake8`, `mypy` and `pytest` passed in the CI.

We use **GitHub Projects** to keep track of issues, write descriptions and visualize the
progress of the project. When bugs were found or new tasks arose, we created a new issue and
assigned someone to it. This workflow worked very well for us, since we worked long distance
most of the time and were still able to make steady progress.

#### Task division

| Task | Martin | Daniel |
|---|---|---|
| GitHub repository and GitHub Project setup | ✅ | |
| Config parsing | ✅ | |
| Makefile setup | | ✅ |
| Pygame setup (window, screen, buttons, canvas) | | ✅ |
| Player (movement, sprite, collisions) | ✅ | |
| Maze generation | ✅ | |
| Collectibles (pac-gums, super pac-gums, fruit system) | ✅ | |
| Ghosts (algorithm, player death sprites, afraid state) | | ✅ |
| Dev mode screen | | ✅ |
| Cheats | | ✅ |
| Shader | | ✅ |
| Project packaging | ✅ | |
| GitHub workflows | ✅ | |
| Game sprites | ✅ | ✅ |
| UI and frontend design | ✅ | ✅ |
| Fonts | ✅ | ✅ |
| Asset implementation | ✅ | ✅ |

## ℹ️ Additional Information of Project

### 🛠️ Dev Mode
A log panel on the left side of the screen is always visible. It shows warnings
(like a highscore file that can't be saved) and anything typed in dev mode.
Older messages fade out at the top to make room for new ones.

**Controls:**
- `Esc` -> pause the game
- `Ctrl + T` (in the pause menu) -> open dev mode, the game dims and the log lights up
- `Enter` -> submit the typed line
- `Esc` or `Ctrl + T` -> close dev mode and go back to the pause menu

#### Cheat codes
**Cheat codes:** type `/` followed by the code (case doesn't matter), then `Enter`.

| Code | Effect | Type |
|---|---|---|
| `/IMMORTAL` | Ghosts can't hurt you | Toggle |
| `/ZOOMZOOM` | Pac-Man moves faster | Toggle |
| `/FREEZEUP` | Freezes the ghosts | Toggle |
| `/PACMINER` | `SPACE` breaks walls | Toggle |
| `/SKIPZONE` | Skip the current level | One-shot |
| `/MORELIFE` | Extra life | One-shot |
| `/SUPERPAC` | Ghosts run away | One-shot |
| `/NOCHEATS` | Turn off every active cheat | One-shot |

- **Toggle** cheats stay on until typed again or until
`/NOCHEATS`
- **One-shot** cheats apply once
- Every code is confirmed in the log (`IMMORTAL ON`,`MORELIFE used`...), unknown codes show a warning
- Text without `/` is shown as a plain message

### ▶️ Github Actions
Two workflows live in `.github/workflows/`. GitHub runs them on its own virtual machines.

#### CI
File: `ci.yml` | Runs on: every **pull request** to `main`

It installs the project with `uv sync --locked` and then runs the checks:

- `flake8`: style
- `mypy --strict`: type checking
- `pytest`: tests

The pull request can only be merged when the check is green. A failing run shows the exact
error with `gh run view --log-failed`.

#### Build Zips
File: `package.yml` | Runs: **manually** (`workflow_dispatch`)

PyInstaller can't cross-compile, so one job per operating system builds the app on a machine
running that system. All three are built from the same commit:

| Runner | Result |
|---|---|
| `ubuntu-latest` | `pac-man-<version>-linux.zip` (x86_64) |
| `windows-latest` | `pac-man-<version>-windows.zip` (x64) |
| `macos-latest` | `pac-man-<version>-macos.zip` (Apple Silicon) |

**How it works:** for each OS the job checks out the code, installs `uv`, builds the app
(`make package` on macOS and Linux, the equivalent `uv` and PyInstaller commands on Windows),
zips the result, and uploads the zip as an **artifact**. The version in the file name is read
from `pyproject.toml`.

**Run it**

- On GitHub: **Actions** tab → *Build zips* → **Run workflow**.
- From the terminal:

```sh
gh workflow run package.yml --ref <branch>
gh run watch
```

**Get the zips**

- On GitHub: open the finished run and download the files from **Artifacts** at the bottom.
- From the terminal:

```sh
gh run download <run-id> -D ./builds
```

>Artifacts expire after 90 days (the GitHub default). Each download is a zip containing the real
>zip, so extract the outer one once. A build only runs on the CPU type of its runner: the Linux
>zip is x86_64, so it won't run on an ARM machine.

## 📖 Resources
This is a list of multiple resources use throughout the life-cycle of the project

### 🐍 Python
- [Python argparse: Syntax, Usage, and Examples](https://mimo.org/glossary/python/argparse)
- [How to Pass Command-Line Arguments in pytest](https://medium.com/@johnidouglasmarangon/how-to-pass-command-line-arguments-in-pytest-custom-addoptions-a706bae89d05)

#### Pygame
- [Pygame Docs](https://www.pygame.org/docs/)
- [How to load Custom Fonts](https://www.makeuseof.com/pygame-fonts-text-effects-how-load/)
- [Pygame-ce Docs](https://pyga.me/docs/)
- [How to create a text input box with Pygame](https://www.geeksforgeeks.org/python/how-to-create-a-text-input-box-with-pygame/)
- [Pygame - Character Animation](https://www.geeksforgeeks.org/python/pygame-character-animation/)

#### Pyinstaller
- [A Guide to Python Packaging](https://www.the-odd-dataguy.com/en/blog/2026/03/24/python-package-how-to/)
- [Four Ways to Package a Python Project into an executable EXE program](https://medium.com/@tubelwj/four-ways-to-package-a-python-project-into-an-executable-exe-program-fe75b079ee84)
- [PyInstaller vs Nuitka](https://medium.com/@mpyatishev/python-on-the-go-pyinstaller-and-nuitka-d76e18650763)
- [Pyinstaller Spec File Tutorial](https://coderslegacy.com/pyinstaller-spec-file-tutorial/)
- [Pyinstaller docs](https://pyinstaller.org/en/stable/index.html)

### 😺 GitHub
- [GitHub Branching Name Best Practices](https://dev.to/jps27cse/github-branching-name-best-practices-49ei)
- [GitHub Issues Documentation](https://docs.github.com/en/issues)
- [GitHub Repository vs Project](https://gitprotect.io/blog/github-repository-vs-project/)
- [CLI GitHub](https://cli.github.com/)
- [Managing remote repositories](https://docs.github.com/en/get-started/git-basics/managing-remote-repositories)
- [Push 2 different githubs](https://www.youtube.com/watch?v=mIH_heuc1Y0)
- [Matrix Builds](https://www.geeksforgeeks.org/git/the-matrix-strategy-in-github-actions/)
- [Github Actions](https://docs.github.com/en/actions/get-started/understand-github-actions)
- [Running GitHub Actions on Multiple Operating Systems](https://medium.com/@ath.bapat/run-github-actions-on-multiple-operating-systems-using-matrix-strategy-60840f551a09)

### 📋 Other Stuff
- [The Pac-Man Dossier by Jamey Pittman](https://pacman.holenet.info/)
- [Input buffering](https://www.geeksforgeeks.org/compiler-design/input-buffering-in-compiler-design/)
- [How To Play](https://pacmanonline.org/guide)

## 🤖 AI Usage

**AI was not used to write full features.** The game's features and logic were designed and
implemented by Martin™ and Daniel™. AI-suggested snippets were reviewed, tested and adapted before
being used.

**Where AI was used:**
- **Formatting and structure:** organising this README and the project notes.
- **Troubleshooting:** reading error messages and finding the cause of bugs and build problems
  (packaging, Makefile, CI, virtual machine testing).
- **Learning:** acting as a teacher to explain concepts (PyInstaller, GitHub Actions, packaging,
  testing) so we could implement them ourselves.
- **Project management:** writing issues, descriptions and sub-issues.
- **Supporting material:** docstrings, test updates and small snippets or configuration for the
  packaging setup, which we then reviewed and ran ourselves.
- **Publishing:** the text and layout of the itch.io page.

**What AI was not used for:**
- Writing complete features or game logic
- Replacing our own understanding of the code. Everything in the project can be explained by
  the person who submitted it.

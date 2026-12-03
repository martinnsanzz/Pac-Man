# Built-in modules
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "assets"
HUD = ASSETS / "hud"
FONTS = ASSETS / "fonts"
SFX = ASSETS / "sfx"


class PathsBase():
    """Base class for groups of asset path constants.

    Subclasses declare ``pathlib.Path`` class attributes. Call
    ``validate()`` on a subclass to check that those files exist on disk.
    """
    @classmethod
    def validate(cls) -> list[str]:
        """Return a description of each missing path declared on the class.

        Inspect only the ``Path`` attributes defined directly on ``cls`;`
        attributes inherited from a parent class are not checked.

        Returns:
            A list of ``"NAME: relative/path"`` strings, one per path that does
            not exist, with the path relative to ``ROOT`` in POSIX form. The
            list is empty when every path exists.
        """
        return [f"{name}: {value.relative_to(ROOT).as_posix()}"
                for name, value in vars(cls).items()
                if isinstance(value, Path) and not value.exists()]


class FontsPaths(PathsBase):
    """Paths to the font files used by the game.

    Attributes:
        CRACKMAN: Path to the Crackman ``.TTF`` font.
        ARCADECLASSIC: Path to the ARCADECLASSIC ``.TTF`` font.
        ARCADEBUTTON: Path to the ARCADECLASSIC ``.TTF`` font.
        DIGITAL808: Path to the Digital808 ``.TTF`` font.
        BARCADE: Path to the barcadenobar ``.ttf`` font.
    """
    CRACKMAN = (FONTS / "CRACKMAN" / "Crackman").with_suffix(".TTF")
    ARCADECLASSIC = (FONTS / "ARCADECLASSIC" / "ARCADECLASSIC") \
        .with_suffix(".TTF")
    DIGITAL808 = (FONTS / "digital808" / "Digital808").with_suffix(".TTF")
    BARCADE = (FONTS / "barcade" / "barcadenobar").with_suffix(".ttf")
    CAIROPIXEL = (FONTS / "cairopixel" / "Cairopixel") \
        .with_suffix(".ttf")


class TilemapPath(PathsBase):
    """Path to the tilemap image.

    Attributes:
        TILEMAP: Path to the tilemap ``.png`` file.
    """
    TILEMAP = (ASSETS / "tilemap" / "tilemap").with_suffix(".png")


class HudPaths(PathsBase):
    """Paths to HUD files.

    Attributes:
        LIVE: Path to hud live symbol ``.png`` file.
    """
    LIVE = (HUD / "live").with_suffix(".png")


class SpritesPaths(PathsBase):
    """Paths to sprite files.

    Attributes:
        PAC_MAN_MOVING: Path to the Pac-Man moving spritesheet ``.png``
            file.
        PAC_MAN_DEAD: Path to the Pac-Man dying spritesheet ``.png`` file.
        FRUITS: Path to the fruits spritesheet ``.png`` file.
        SUPER_GUM: Path to the super_gum spritesheet ``.png`` file.
        BLINKY: Path to the Blinky ghost spritesheet ``.png`` file.
        CLYDE: Path to the Clyde ghost spritesheet ``.png`` file.
        INKY: Path to the Inky ghost spritesheet ``.png`` file.
        PINKY: Path to the Pinky ghost spritesheet ``.png`` file.
        GHOST_SCARED: Path to the scared ghost spritesheet ``.png`` file.
        GHOST_EATEN: Path to the eaten ghost spritesheet ``.png`` file.
    """
    PAC_MAN_MOVING = (ASSETS / "player" /
                      "PacMan-Moving-SpriteSheet").with_suffix(".png")
    PAC_MAN_DEAD = (ASSETS / "player" /
                    "PacMan-Dead-SpriteSheet").with_suffix(".png")
    FRUITS = (ASSETS / "collectibles" /
              "Fruits-SpriteSheet").with_suffix(".png")
    SUPER_GUM = (ASSETS / "collectibles" /
                 "Super-Gum-SpriteSheet").with_suffix(".png")
    BLINKY = (ASSETS / "ghost" / "Blinky-SpriteSheet").with_suffix(".png")
    CLYDE = (ASSETS / "ghost" / "Clyde-SpriteSheet").with_suffix(".png")
    INKY = (ASSETS / "ghost" / "Inky-SpriteSheet").with_suffix(".png")
    PINKY = (ASSETS / "ghost" / "Pinky-SpriteSheet").with_suffix(".png")
    GHOST_SCARED = (ASSETS / "ghost" /
                    "Ghost-Scared-SpriteSheet").with_suffix(".png")
    GHOST_EATEN = (ASSETS / "ghost" /
                   "Ghost-Eaten-SpriteSheet").with_suffix(".png")


class SfxPaths(PathsBase):
    """Paths to SFX files.

    Attributes:
        MENU_MOVE: Path to the menu move sound ``.mp3`` file.
        MENU_SELECT: Path to the menu selection sound ``.mp3`` file.
    """
    MENU_MOVE = (SFX / "menu_move").with_suffix(".mp3")
    MENU_SELECT = (SFX / "menu_select").with_suffix(".mp3")

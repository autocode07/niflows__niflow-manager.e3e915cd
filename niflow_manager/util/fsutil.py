from pathlib import Path
import enum
import shutil


class CopyPolicy(enum.Enum):
    OVERWRITE = enum.auto()
    IGNORE = enum.auto()
    APPEND = enum.auto()


def copytree(src, dst, *, policy=CopyPolicy.IGNORE, mapping=None):
    """A generally forgiving variant of shutil.copytree that allows
    format-string style substitution to file names and contents.
    """
    if mapping is None:
        mapping = {}
    src = Path(src)
    dst = Path(dst)
    if not src.exists():
        raise FileNotFoundError(src)
    dst.mkdir(parents=True, exist_ok=True)

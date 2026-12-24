
import configparser
import os
import tempfile
from pathlib import Path


def read_ini(path, section, defaults=None):
    cp = configparser.ConfigParser()

    if Path(path).exists():
        cp.read(path, encoding="utf-8")

    if cp.has_section(section):
        return dict(cp[section])

    return dict(defaults or {})


def write_sections(path, updates):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    cp = configparser.ConfigParser()

    if path.exists():
        cp.read(path, encoding="utf-8")

    for section, values in updates.items():
        if not cp.has_section(section):
            cp.add_section(section)

        for key, value in values.items():
            if value is None:
                if cp.has_option(section, key):
                    cp.remove_option(section, key)
            else:
                cp.set(section, key, str(value))

    fd, tmp = tempfile.mkstemp(
        dir=path.parent,
        prefix=path.name,
        text=True
    )

    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            cp.write(f)
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp, path)

    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)

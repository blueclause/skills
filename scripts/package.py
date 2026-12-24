"""Build one reproducible upload archive per skill. Run from any directory."""

from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


root = Path(__file__).resolve().parents[1]
downloads = root / "downloads"
downloads.mkdir(exist_ok=True)

for source in sorted((root / "skills").glob("*/SKILL.md")):
    name = source.parent.name
    entry = ZipInfo(f"{name}/SKILL.md")
    entry.create_system = 3
    entry.external_attr = 0o100644 << 16
    with ZipFile(downloads / f"{name}.zip", "w") as archive:
        archive.writestr(entry, source.read_bytes(), compress_type=ZIP_DEFLATED)

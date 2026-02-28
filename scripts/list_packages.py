from pathlib import Path
import zipfile

packages = sorted(Path.cwd().glob("*.zip"))
if not packages:
    print("No packages found.")
    raise SystemExit(1)

print("LibTerm Packages")
for package in packages:
    with zipfile.ZipFile(package) as archive:
        members = [m for m in archive.namelist() if m.endswith(".py")]
    print(f"- {package.stem} ({len(members)} python files)")

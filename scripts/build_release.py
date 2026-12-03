"""Build release ZIPs from the repository's skills."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile


ROOT = Path(__file__).resolve().parents[1]
OPENAI_METADATA = Path("agents/openai.yaml")
PLUGIN_MANIFESTS = {
    "claude": ".claude-plugin/plugin.json",
    "codex": "plugin.json",
}


def add_skill(bundle, directory, target, *, include_openai_metadata):
    for source in sorted(directory.rglob("*")):
        relative = source.relative_to(directory)
        if not source.is_file() or any(part.startswith(".") for part in relative.parts):
            continue
        if relative == OPENAI_METADATA and not include_openai_metadata:
            continue
        bundle.write(source, (target / relative).as_posix())


def build_release(output):
    output.mkdir(parents=True, exist_ok=True)
    skills = sorted(manifest.parent for manifest in ROOT.glob("skills/*/SKILL.md"))
    for skill in skills:
        target = Path(skill.name)
        with ZipFile(output / f"{skill.name}.zip", "w", ZIP_DEFLATED) as bundle:
            add_skill(bundle, skill, target, include_openai_metadata=False)
            bundle.write(ROOT / "LICENSE", (target / "LICENSE").as_posix())

    for provider, manifest in PLUGIN_MANIFESTS.items():
        archive = output / f"turkish-legal-skills-{provider}-plugin.zip"
        with ZipFile(archive, "w", ZIP_DEFLATED) as bundle:
            bundle.write(ROOT / manifest, manifest)
            bundle.write(ROOT / "LICENSE", "LICENSE")
            for skill in skills:
                add_skill(
                    bundle,
                    skill,
                    skill.relative_to(ROOT),
                    include_openai_metadata=provider == "codex",
                )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", nargs="?", type=Path, default=ROOT / "dist")
    build_release(parser.parse_args().output)

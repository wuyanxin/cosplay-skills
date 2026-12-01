#!/usr/bin/env python3
"""Link English (default) or Chinese cosplay skills into a Codex skills directory."""

import argparse
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
BUNDLES = {
    "en": ROOT / "skills",
    "zh": ROOT / "locales" / "zh-CN" / "skills",
}


def bundle_for(language):
    return BUNDLES["zh" if language == "zh-CN" else language]


def skill_names(bundle):
    return sorted(path.name for path in bundle.iterdir() if (path / "SKILL.md").is_file())


def owned_skill_link(link, name):
    return link.is_symlink() and any(link.resolve() == (bundle / name).resolve() for bundle in BUNDLES.values())


def replace_link(link, source):
    temporary = link.with_name(f".{link.name}.cosplay-{os.getpid()}.tmp")
    try:
        temporary.symlink_to(source, target_is_directory=True)
        os.replace(temporary, link)
    finally:
        if temporary.is_symlink():
            temporary.unlink()


def install(language="en", scope="user", project_root=None, target=None, selected=None, dry_run=False):
    bundle = bundle_for(language)
    available = skill_names(bundle)
    if not available:
        raise ValueError(f"No skills found in {bundle}")
    names = sorted(set(selected)) if selected else available
    unknown = sorted(set(names) - set(available))
    if unknown:
        raise ValueError(f"Unknown skills: {', '.join(unknown)}")
    if target is None:
        if scope == "user":
            target = Path.home() / ".agents" / "skills"
        else:
            project = Path(project_root or Path.cwd()).expanduser().resolve()
            if not project.is_dir():
                raise ValueError(f"Project directory does not exist: {project}")
            target = project / ".agents" / "skills"
    target = Path(target).expanduser()

    # This repository links its entire project skills directory. Switch that one
    # link only when it already points to a known bundle, or create it for a new
    # project-wide installation. Never follow it to write into the source bundle.
    if target.is_symlink():
        if not any(target.resolve() == source.resolve() for source in BUNDLES.values()):
            raise FileExistsError(f"Unrelated skills link exists: {target}")
        if selected:
            raise ValueError("A per-skill selection cannot replace an existing bundle-wide link")
        if not dry_run and target.resolve() != bundle.resolve():
            replace_link(target, bundle)
        return [(target, bundle)]
    if not target.exists() and scope == "project" and not selected:
        if not dry_run:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.symlink_to(bundle, target_is_directory=True)
        return [(target, bundle)]
    if target.exists() and not target.is_dir():
        raise FileExistsError(f"Skills target is not a directory: {target}")

    # Preflight the whole batch so a foreign skill is never overwritten after
    # some links have already changed.
    for name in names:
        link = target / name
        if (link.exists() or link.is_symlink()) and not owned_skill_link(link, name):
            raise FileExistsError(f"Existing skill is not managed by cosplay: {link}")
    if not dry_run:
        target.mkdir(parents=True, exist_ok=True)
        for name in names:
            link = target / name
            source = bundle / name
            if link.is_symlink():
                if link.resolve() != source.resolve():
                    replace_link(link, source)
            else:
                link.symlink_to(source, target_is_directory=True)
    return [(target / name, bundle / name) for name in names]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lang", choices=("en", "zh", "zh-CN"), default="en", help="Skill language; default: en")
    parser.add_argument("--scope", choices=("user", "project"), default="user", help="Install scope; default: user")
    parser.add_argument("--project-root", type=Path, help="Project root for --scope project; default: current directory")
    parser.add_argument("--target", type=Path, help="Override the destination skills directory")
    parser.add_argument("--skill", action="append", dest="selected", help="Install only this skill; repeat as needed")
    parser.add_argument("--dry-run", action="store_true", help="Check and print planned links without changing files")
    args = parser.parse_args()
    try:
        actions = install(args.lang, args.scope, args.project_root, args.target, args.selected, args.dry_run)
    except (ValueError, OSError) as error:
        parser.exit(1, f"Installation failed: {error}\n")
    verb = "Would link" if args.dry_run else "Linked"
    for destination, source in actions:
        print(f"{verb} {destination} -> {source}")


if __name__ == "__main__":
    main()

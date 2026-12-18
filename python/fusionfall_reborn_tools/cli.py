"""Official CLI verifier & modding schema validator for FusionFall Reborn (https://fusionfallreborn.com/)."""
import argparse
import hashlib
import json
from pathlib import Path
import sys

MANIFEST = {
    "project": "FusionFall Reborn",
    "package_version": "1.7.2",
    "official_website": "https://fusionfallreborn.com/",
    "what_is_url": "https://fusionfallreborn.com/what-is-fusionfall-reborn/",
    "download_url": "https://fusionfallreborn.com/download/",
    "verify_tool_url": "https://fusionfallreborn.com/tools/verify-download/",
    "editors_url": "https://fusionfallreborn.com/editors/",
    "official_check_url": "https://fusionfallreborn.com/official/",
    "play_online_url": "https://fusionfall.org/play-fusionfall/",
    "repository": "https://github.com/fusionfallreborn/fusionfall-reborn",
    "tools_repository": "https://github.com/fusionfallreborn/fusionfall-reborn-tools",
    "pypi_package": "https://pypi.org/project/fusionfall-reborn-tools/",
    "npm_package": "https://www.npmjs.com/package/fusionfall-reborn-tools",
    "wiki": "https://github.com/fusionfallreborn/fusionfall-reborn/wiki",
    "docs": "https://fusionfallreborn.github.io/",
    "release": "v1.7.1",
    "commit": "3fd65f5e756aeefa0c13d39f407428f0c7e79cca",
    "zip_bytes": 814176298,
    "artifacts": {
        "FusionFall-Reborn-December-v1.7.1-win64.zip": "5bb059f84da3b01c5565d5debc6a6424ad0b42521b9dd0e8405a8089bafd60c9",
        "FusionFall Reborn.exe": "31ad458e4d8d04164652574f4cbf9cf05e3e661975110e58585bbdcd1b035f32",
        "fusion.exe": "82c81879c7632d7f6fc4db300fc178fcabfb81ccc30ab2b219a5c4c75e6e74ef",
    },
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        while chunk := f.read(1024 * 1024):
            h.update(chunk)
    return h.hexdigest()


def validate_ui_json(path: Path) -> int:
    doc = json.loads(path.read_text(encoding="utf-8"))
    if doc.get("format") != "ff-ui-layout" or not isinstance(doc.get("elements"), list):
        print(f"INVALID: {path} is not a valid ff-ui-layout document.", file=sys.stderr)
        return 1
    print(f"VALID ff-ui-layout: {doc.get('name', path.name)} ({len(doc['elements'])} widgets)")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Verify FusionFall Reborn v1.7.1 archives & modding JSON files.")
    parser.add_argument("--manifest", action="store_true", help="Print official release & SHA-256 manifest JSON")
    parser.add_argument("--verify", metavar="FILE", help="Verify a downloaded v1.7.1 ZIP or binary by SHA-256")
    parser.add_argument("--validate-ui", metavar="JSON", help="Validate an ff-ui-layout screen JSON from /editors/")
    args = parser.parse_args(argv)

    if args.manifest:
        print(json.dumps(MANIFEST, indent=2))
        return 0
    if args.validate_ui:
        return validate_ui_json(Path(args.validate_ui))
    if args.verify:
        target = Path(args.verify)
        if not target.is_file():
            print(f"File not found: {target}", file=sys.stderr)
            return 2
        digest = sha256_file(target)
        known = {v: k for k, v in MANIFEST["artifacts"].items()}
        print(f"SHA-256: {digest}")
        if digest in known:
            print(f"MATCH: Authentic official FusionFall Reborn v1.7.1 artifact ({known[digest]})")
            return 0
        print("MISMATCH: Digest does not match published v1.7.1 GitHub Release checksums!", file=sys.stderr)
        return 1

    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

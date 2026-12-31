"""Verification suite for the community pack shelf (provenance, symlinks, gate)."""

from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from awpack import cli as awpack_cli

REPO_ROOT = Path(__file__).resolve().parents[1]
PACKS_DIR = REPO_ROOT / "packs"


def _run_json(argv: list[str]) -> tuple[int, dict]:
    buf = io.StringIO()
    err = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(err):
        rc = awpack_cli.main(argv, shelf=PACKS_DIR)
    return rc, json.loads(buf.getvalue())


def test_shelf_declares_community_provenance_and_lists_cleanly() -> None:
    shelf_yaml = (PACKS_DIR / "shelf.yaml").read_text(encoding="utf-8")
    assert "provenance: community" in shelf_yaml.splitlines()

    reg = awpack_cli.PackRegistry(PACKS_DIR)
    count = reg.discover()
    assert reg.errors == []
    assert reg.provenance == "community"
    assert count >= 1

    rc, obj = _run_json(["list", "--json"])
    assert rc == 0 and obj["ok"] is True
    assert obj["provenance"] == "community"
    assert any(p["id"] == "hello-community" for p in obj["packs"])


def test_every_community_pack_has_readme_no_symlinks_and_shows_cleanly() -> None:
    pack_dirs = [p for p in sorted(PACKS_DIR.iterdir()) if p.is_dir()]
    assert pack_dirs
    for pack_dir in pack_dirs:
        assert (pack_dir / "pack.yaml").is_file(), f"{pack_dir.name} missing pack.yaml"
        assert (pack_dir / "README.md").is_file(), f"{pack_dir.name} missing README.md"
        assert awpack_cli._assert_no_symlinks(pack_dir) is None
        rc, obj = _run_json(["show", pack_dir.name, "--json"])
        assert rc == 0 and obj["ok"] is True and obj["id"] == pack_dir.name


def test_community_install_refuses_without_flag_and_succeeds_with_allow_community(
    tmp_path: Path,
) -> None:
    dest = tmp_path / "agents"
    rc, obj = _run_json(["install", "hello-community", "--dest", str(dest), "--json"])
    assert rc == 1 and obj["ok"] is False
    assert "--allow-community" in obj["detail"]
    assert not (dest / "hello-community").exists()

    rc2, obj2 = _run_json(
        [
            "install",
            "hello-community",
            "--dest",
            str(dest),
            "--allow-community",
            "--json",
        ]
    )
    assert rc2 == 0 and obj2["ok"] is True and obj2["provenance"] == "community"
    assert (dest / "hello-community" / "pack.yaml").is_file()

    rc3, obj3 = _run_json(["verify", "hello-community", "--dest", str(dest), "--json"])
    assert rc3 == 0 and obj3["ok"] is True

    rc4, obj4 = _run_json(["remove", "hello-community", "--dest", str(dest), "--json"])
    assert rc4 == 0 and obj4["ok"] is True
    assert not (dest / "hello-community").exists()

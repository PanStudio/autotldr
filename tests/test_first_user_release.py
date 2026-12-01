"""Release artifacts must be installable, privacy-safe, and gateable."""

from __future__ import annotations

import hashlib
import io
import json
import subprocess
import sys
import tarfile
import zipfile
from pathlib import Path


def _fake_distributions(root: Path, *, version: str = "0.1.0") -> Path:
    root.mkdir()
    wheel = root / f"autotldr-{version}-py3-none-any.whl"
    with zipfile.ZipFile(wheel, "w") as archive:
        archive.writestr(
            f"autotldr-{version}.dist-info/METADATA",
            f"Metadata-Version: 2.4\nName: autotldr\nVersion: {version}\n",
        )
    sdist = root / f"autotldr-{version}.tar.gz"
    payload = f"Metadata-Version: 2.4\nName: autotldr\nVersion: {version}\n".encode()
    with tarfile.open(sdist, "w:gz") as archive:
        member = tarfile.TarInfo(f"autotldr-{version}/PKG-INFO")
        member.size = len(payload)
        member.mtime = 0
        archive.addfile(member, io.BytesIO(payload))
    return root


def test_release_bundle_is_versioned_checksummed_and_reproducible(tmp_path):
    repository = Path(__file__).resolve().parents[1]
    dist = _fake_distributions(tmp_path / "dist")
    script = repository / "scripts" / "build_release_bundle.py"
    support = "private GitHub security advisory"
    outputs = [tmp_path / "bundle-one", tmp_path / "bundle-two"]
    reports = []

    for output in outputs:
        completed = subprocess.run(
            [
                sys.executable,
                str(script),
                str(dist),
                str(output),
                "--support",
                support,
            ],
            check=True,
            capture_output=True,
            text=True,
        )
        reports.append(json.loads(completed.stdout))

    first = outputs[0]
    manifest = json.loads((first / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["schema"] == "autotldr-release-bundle-v1"
    assert manifest["version"] == "0.1.0"
    assert manifest["support"] == support
    guide = (first / "README.md").read_text(encoding="utf-8")
    assert "AutoTLDR 0.1.0 installation guide" in guide
    assert support in guide
    assert "{{" not in guide

    checksums = (first / "SHA256SUMS").read_text(encoding="ascii").splitlines()
    assert checksums
    for line in checksums:
        expected, relative = line.split("  ", 1)
        payload = first / relative
        assert payload.is_file()
        assert hashlib.sha256(payload.read_bytes()).hexdigest() == expected

    assert reports[0]["archive_sha256"] == reports[1]["archive_sha256"]
    with zipfile.ZipFile(str(first) + ".zip") as archive:
        names = archive.namelist()
    assert names
    assert all(name.startswith("autotldr-0.1.0/") for name in names)

    refused = subprocess.run(
        [
            sys.executable,
            str(script),
            str(dist),
            str(first),
            "--support",
            support,
        ],
        check=False,
        capture_output=True,
        text=True,
    )
    assert refused.returncode == 1
    assert "refusing to overwrite" in refused.stderr

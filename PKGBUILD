# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=gflow-cli
_name=${pkgname//-/_}
pkgver=0.122.0
pkgrel=1
pkgdesc="Command-line tool and MCP server that drives Google Flow for Nano Banana images and Veo video"
arch=('any')
url="https://github.com/ffroliva/gflow-cli"
license=('MIT')
# python-python-multipart has no importer because starlette loads it lazily for the image-edit
# endpoint, which answers 500 without it. uvicorn is imported as a library by gflow serve.
# Upstream caps Playwright below 1.66 because an untested minor once made a video run hang
# silently; 1.66 passed the offline suite and a live image generation here, so the cap stays
# off until upstream widens it (it protects the video path, which we have not exercised).
# 'python-playwright<1.66'
depends=('python' 'python-anyio' 'python-browser-cookie3' 'python-click' 'python-dotenv'
         'python-fastapi' 'python-httpx' 'python-mcp' 'python-pydantic' 'python-pydantic-settings'
         'python-platformdirs' 'python-playwright>=1.65.2'
         'python-python-multipart' 'python-rich' 'python-starlette'
         'python-structlog' 'python-tenacity' 'uvicorn')
optdepends=('chromium: browser that drives Flow (or run "playwright install chromium")'
            'python-av: video assembly, extension and caption commands (chain extra)'
            'python-pillow: seed frames for video chains (chain extra)'
            'python-edge-tts: local narration through Edge TTS (tts extra)')
makedepends=('python-build' 'python-hatchling' 'python-installer' 'python-wheel')
source=("https://files.pythonhosted.org/packages/source/${pkgname::1}/${pkgname}/${_name}-${pkgver}.tar.gz")
sha256sums=('e3ec4e2c74ca83d4708000232930cf0481a24c2190af3e20f3582e3796abc94b')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${pkgname}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_name}-${pkgver}"
  python -m build --wheel --no-isolation
}

# Upstream's suite is not the gate: its browser tests need a signed-in Flow session. The packaged
# artifact is exercised instead -- pkgver, the image catalog, every shipped import, and a real
# --no-spend MCP session that must register the read tools and withhold the spending ones.
check() {
  cd "${_name}-${pkgver}"
  local checkroot="${srcdir}/check-root"
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "${checkroot}"
  mkdir -p "${checkroot}/home"
  python -m installer --destdir="${checkroot}" dist/*.whl || {
    printf 'error: installing the built wheel into the check root failed\n' >&2
    exit 1
  }

  HOME="${checkroot}/home" XDG_CONFIG_HOME="${checkroot}/home/.config" \
    XDG_DATA_HOME="${checkroot}/home/.local/share" XDG_CACHE_HOME="${checkroot}/home/.cache" \
    XDG_STATE_HOME="${checkroot}/home/.local/state" \
    PYTHONNOUSERSITE=1 PYTHONPATH="${checkroot}${purelib}" \
    python - "${checkroot}/usr/bin/gflow" "${pkgver}" <<'PY' || exit 1
import asyncio
import importlib
import json
import os
import pkgutil
import subprocess
import sys

GFLOW, PKGVER = sys.argv[1], sys.argv[2]

# Only imports needing an optdepends or upstream-extra module may fail.
EXTRA_DEPENDENCIES = {
    "av": "python-av",
    "edge_tts": "python-edge-tts",
    "PIL": "python-pillow",
    "s3fs": "python-s3fs",
    "gcsfs": "python-gcsfs",
    "patchright": "python-patchright",
}

import gflow_cli

unexpected = []
for module in pkgutil.walk_packages(gflow_cli.__path__, gflow_cli.__name__ + "."):
    try:
        importlib.import_module(module.name)
    except ModuleNotFoundError as missing:
        if missing.name not in EXTRA_DEPENDENCIES:
            unexpected.append(f"{module.name}: no module named {missing.name}")
    except Exception as exc:
        unexpected.append(f"{module.name}: {exc!r}")
if unexpected:
    raise SystemExit("error: shipped modules fail to import:\n  " + "\n  ".join(unexpected))

version = subprocess.run([GFLOW, "--version"], capture_output=True, text=True, timeout=120)
if version.returncode != 0:
    raise SystemExit(f"error: gflow --version failed: {version.stderr[-400:]}")
if PKGVER not in version.stdout:
    raise SystemExit(f"error: reported version is not pkgver: {version.stdout.strip()}")

# JSON, not the table: the table wraps model names at narrow terminal widths.
models = subprocess.run([GFLOW, "models", "--json"], capture_output=True, text=True, timeout=120)
if models.returncode != 0:
    raise SystemExit(f"error: gflow models failed: {models.stderr[-400:]}")
labels = [
    model.get("label", "")
    for group in json.loads(models.stdout).values()
    if isinstance(group, dict)
    for model in group.get("models", [])
]
for expected in ("Nano Banana 2.1", "Nano Banana Pro", "Nano Banana 2 Lite"):
    if not any(label.startswith(expected) for label in labels):
        raise SystemExit(f"error: image model missing from catalog: {expected}")

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

EXPECTED_TOOLS = {"gflow_list_models", "gflow_auth_status", "gflow_get_credits"}
SPENDING_TOOLS = {"gflow_generate_image", "gflow_generate_video", "gflow_edit_video"}


async def check_mcp() -> None:
    server = StdioServerParameters(
        command=GFLOW, args=["mcp", "run", "--no-spend"], env=dict(os.environ)
    )
    async with asyncio.timeout(180), stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            tools = {tool.name for tool in (await session.list_tools()).tools}
            missing = EXPECTED_TOOLS - tools
            if missing:
                raise SystemExit(f"error: missing MCP tools: {sorted(missing)}")
            leaked = SPENDING_TOOLS & tools
            if leaked:
                raise SystemExit(f"error: --no-spend registered spending tools: {sorted(leaked)}")


asyncio.run(check_mcp())
print("check: imports, version, model catalog and no-spend MCP session verified")
PY
}

package() {
  cd "${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  local purelib
  purelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"

  # Generated from the packaged binary so they cannot describe commands the package omits.
  local shell
  for shell in bash zsh fish; do
    _GFLOW_COMPLETE=${shell}_source PYTHONPATH="${pkgdir}${purelib}" \
      HOME="${srcdir}/completion-home" "${pkgdir}/usr/bin/gflow" > "${srcdir}/gflow.${shell}" || {
      printf 'error: generating the %s completion failed\n' "$shell" >&2
      exit 1
    }
    if ! test -s "${srcdir}/gflow.${shell}"; then
      printf 'error: the %s completion came out empty\n' "$shell" >&2
      exit 1
    fi
  done
  install -Dm644 "${srcdir}/gflow.bash" "${pkgdir}/usr/share/bash-completion/completions/gflow"
  install -Dm644 "${srcdir}/gflow.zsh" "${pkgdir}/usr/share/zsh/site-functions/_gflow"
  install -Dm644 "${srcdir}/gflow.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/gflow.fish"

  # Upstream keeps the disclaimer out of the wheel; the tool drives Flow's UI on the user's account.
  install -Dm644 DISCLAIMER.md "${pkgdir}/usr/share/doc/${pkgname}/DISCLAIMER.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

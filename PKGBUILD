# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=mistral-vibe-bin
pkgver=3.2.10
pkgrel=1
pkgdesc='Minimal CLI coding agent by Mistral (binary release)'
arch=('x86_64' 'aarch64')
url='https://github.com/mistralai/mistral-vibe'
license=(Apache-2.0)
provides=("mistral-vibe=${pkgver}")
conflicts=('mistral-vibe')
depends=(
    "python"
    "python-agent-client-protocol"
    "python-anyio"
    "python-authlib"
    "python-beautifulsoup4"
    "python-brotli"
    "python-cachetools"
    "python-certifi"
    "python-charset-normalizer"
    "python-croniter"
    "python-dateutil"
    "python-dotenv"
    "python-filelock"
    "python-gitpython"
    "python-giturlparse"
    "python-google-auth"
    "python-httpx"
    "python-httpx2"
    "python-jsonpatch"
    "python-jsonpointer"
    "python-keyring"
    "python-markdownify"
    "python-mcp"
    "python-miniaudio"
    "python-mistralai"
    "python-opentelemetry-api"
    "python-opentelemetry-exporter-otlp"
    "python-opentelemetry-sdk"
    "python-opentelemetry-semantic-conventions"
    "python-pydantic"
    "python-pydantic-settings"
    "python-rfc8785"
    "python-sentry_sdk"
    "python-setproctitle"
    "python-structlog"
    "python-tenacity"
    "python-tomlkit"
    "python-tree-sitter"
    "python-tree-sitter-bash"
    "python-truststore"
    "python-uuid-utils"
    "python-watchfiles"
    "python-yaml"
)
makedepends=("python-installer")
# Upstream 3.2.3 added the hardened local web_fetch tool, which needs
# bs4 (python-beautifulsoup4), brotli (python-brotli) and markdownify
# (python-markdownify) at runtime.
# Upstream 3.2.4+ imports mistralai.vibe.harness._project_instructions at
# app-server startup (vibe/app_server/_agents_md_hooks.py), a module shipped
# by the separate PyPI wheel mistralai-vibe-harness (pin: ==0.1.55). It is
# absent from the official repos, so the wheel is bundled as a second source
# and installed next to the main one; without it the app server dies at
# startup ("App server closed unexpectedly"). That wheel needs structlog
# and tenacity at runtime, hence the two extra depends.
# Use the official manylinux_2_28 wheels: they bundle the prebuilt Rust
# artifacts (vibe/_bin/vibe-rs TUI and the mistralai_vibe_local_harness
# native extension) and only need glibc >= 2.28.
# Upstream 3.2.7+ pins mistralai-otel-observability==0.6.1 (module
# mistralai.observability.otel). Only vibe/app_server/_target_genai_spans.py
# imports it, lazily and guarded: without it the optional GenAI span export
# (user-enabled telemetry) logs a warning and is skipped, everything else
# works. No official-repo or AUR package provides it yet, so it is left out
# of depends; packaging it (python-mistralai-otel-observability, pure Python)
# would let that feature work too.
_harnessver=0.1.55
source_x86_64=("https://files.pythonhosted.org/packages/e5/b0/85e05099401bae86499ab9f06108e42e18ebe0407123cb5f5441d124f8da/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
               "https://files.pythonhosted.org/packages/78/34/5bf2a58a25d80d7e6dfe5035f05e499e4a9aa4a75c40c76f9d380b4829cd/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/ce/62/51d07c217488e77473e11927a6ec7c4808672691acae8fe182fd35da2fa6/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
                "https://files.pythonhosted.org/packages/d2/61/2ca6e0fc495c407ad428b01b8a4fdb1a9925fbe94ab8c9ec86e4c568aab3/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('30c9ea9c600416f43e32bde3c4dcec0373405dac40baec6263d8c0d4197c5e90'
                   '01e26b01cb56dabacf5b4d0c1723dec9b2b445bc3b32332aa8efdd5b3d6969cb')
sha256sums_aarch64=('7239f23b90fac4e57aa306eda3aa289a8ba5be61d0a44b67cea31d75b3df1412'
                    '98186a296619ed7cd286e68ea9de9f10ae117ef8bbd1f494b592acef592106be')
noextract=("mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
           "mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
           "mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_x86_64.whl"
           "mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_aarch64.whl")

package() {
    # The wheel ships entry_points.txt (vibe, vibe-acp, vibe-app-server):
    # python-installer generates the /usr/bin scripts, including /usr/bin/vibe,
    # which imports vibe.cli.launcher:main and execs vibe/_bin/vibe-rs.
    # No manual script assembly is needed anymore.
    # The mistralai-vibe-harness wheel installs mistralai/vibe/*, which the
    # system python-mistralai does not ship; there is no file overlap.
    # Glob on ${pkgver}/${_harnessver}: src/ may still hold wheels from a
    # previous version (makepkg does not clean it), which would make
    # installer abort with FileExistsError when re-writing the entry points.
    python -m installer --destdir="$pkgdir" "${srcdir}"/mistral_vibe-${pkgver}-*.whl
    python -m installer --destdir="$pkgdir" "${srcdir}"/mistralai_vibe_harness-${_harnessver}-*.whl
}

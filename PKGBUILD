# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=mistral-vibe-bin
pkgver=3.2.7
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
# by the separate PyPI wheel mistralai-vibe-harness (pin: ==0.1.49). It is
# absent from the official repos, so the wheel is bundled as a second source
# and installed next to the main one; without it the app server dies at
# startup ("App server closed unexpectedly"). That wheel needs structlog
# and tenacity at runtime, hence the two extra depends.
# Use the official manylinux_2_28 wheels: they bundle the prebuilt Rust
# artifacts (vibe/_bin/vibe-rs TUI and the mistralai_vibe_local_harness
# native extension) and only need glibc >= 2.28.
# Upstream 3.2.7 pins mistralai-otel-observability==0.6.1 (module
# mistralai.observability.otel). Only vibe/app_server/_target_genai_spans.py
# imports it, lazily and guarded: without it the optional GenAI span export
# (user-enabled telemetry) logs a warning and is skipped, everything else
# works. No official-repo or AUR package provides it yet, so it is left out
# of depends; packaging it (python-mistralai-otel-observability, pure Python)
# would let that feature work too.
_harnessver=0.1.49
source_x86_64=("https://files.pythonhosted.org/packages/b0/10/5544429c149521a3ab62bfe51373f73a590dbb10fd32972fdd29c03f76b1/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
               "https://files.pythonhosted.org/packages/1b/8a/7d6bd07d58cbe7421f77d0785779cf77f30bf5521055858f36568423c1b6/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/e6/3c/3fd0b57a3063113d51efa73262a2836dd353acb6a52b52c770b9fb49ac87/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
                "https://files.pythonhosted.org/packages/26/1e/368a93685975d2c0e521de8cc4afecb804ca6242213e0a0b2e0ab7ba2fe0/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('b2d997a41dd615ad2a6b49f48cb2d1ce9ef756190b8f591fcb958277a19fe636'
                   '5f68f4617d6972b588a6e0684e41091bb5d157d5170ef8535de3e6e888465ea2')
sha256sums_aarch64=('f82184409d388d1ac4781fe0c981624eb46e0d8472d54ad43be167c080eda424'
                    'f5f6cca2bcc2185deeeead45a8a7af11dffa93f845f51d204dca5dba3d7802be')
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

# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=mistral-vibe-bin
pkgver=3.2.4
pkgrel=2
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
# Upstream 3.2.4 imports mistralai.vibe.harness._project_instructions at
# app-server startup (vibe/app_server/_agents_md_hooks.py), a module shipped
# by the separate PyPI wheel mistralai-vibe-harness (pin: ==0.1.44). It is
# absent from the official repos, so the wheel is bundled as a second source
# and installed next to the main one; without it the app server dies at
# startup ("App server closed unexpectedly"). That wheel needs structlog
# and tenacity at runtime, hence the two extra depends.
# Use the official manylinux_2_28 wheels: they bundle the prebuilt Rust
# artifacts (vibe/_bin/vibe-rs TUI and the mistralai_vibe_local_harness
# native extension) and only need glibc >= 2.28.
# Upstream 3.2.3 also pins mistralai-otel-observability==0.5.2 (module
# mistralai.observability.otel). Only vibe/app_server/_target_genai_spans.py
# imports it, lazily and guarded: without it the optional GenAI span export
# (user-enabled telemetry) logs a warning and is skipped, everything else
# works. No official-repo or AUR package provides it yet, so it is left out
# of depends; packaging it (python-mistralai-otel-observability, pure Python)
# would let that feature work too.
_harnessver=0.1.44
source_x86_64=("https://files.pythonhosted.org/packages/fc/2b/b39fedd6f7aa590f76bb10d38ac33b3ec945b0e8dc4ed0b8baa6be3a1b57/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
               "https://files.pythonhosted.org/packages/17/c8/3b329b2eb1b6ae0eaeea658917c0a9740409cfc86ea427a35bac66bcd7db/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/9d/8e/c0a1e0dc4876a7d42d12c90357dfc8d64ca494f23e394adcb40e0486c136/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
                "https://files.pythonhosted.org/packages/ec/82/f0c7ce0b20ad17bac7ae36b4f2f6939c14e5d5afae502d9a70bf7988612b/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('7f901613cda38911016e3fc1d7bab641830e184ed9961368ed6bae587285d05a'
                   '8c2470717db25efa16c724ed519cb372fdde346b8425643683e5aa38248b7801')
sha256sums_aarch64=('d1bc1f13a3281b94fea5bcda7d4f931f292caaf88b74ad39118f66849f74371d'
                    '65977d70771a44e32a13cd2129674f1bf70651e0200da57525d4977c679aac9b')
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

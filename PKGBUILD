# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=mistral-vibe-bin
pkgver=3.2.9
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
# by the separate PyPI wheel mistralai-vibe-harness (pin: ==0.1.53). It is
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
_harnessver=0.1.53
source_x86_64=("https://files.pythonhosted.org/packages/70/46/b1b18c3f4247fb9713a902a4ab73f5f8c6e59aaa01cba62b6749f4009dba/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
               "https://files.pythonhosted.org/packages/2b/9c/96a9f6b088b1a47d01c8b97be1e0ac72a0916a1bb54296efec4a1c3ac436/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/83/77/5dffa76b44e28e2ccd9ba6ffc08963a42c375e16a41b8c6ca43a7564b52d/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl"
                "https://files.pythonhosted.org/packages/18/d1/4d475b8f96b5c6187cc3cf8ccde3e0d422197aca1afd1c2708f1648e032a/mistralai_vibe_harness-${_harnessver}-cp312-abi3-manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('6876c601f4f997c98c4b375f17f27a80d98724181251e1e17df1fe6a67d0268e'
                   '5bfd711719961e55152e87e7843cdd34ea8fa482896974c1b12502d2c6ad741e')
sha256sums_aarch64=('a097487aa76ac2f94a0f6afe1517b6ed4692105e2c04ca24727f25a028582f7b'
                    '974e03731ca698c2924bba93a531c576ff7b785c316d8d9e00e7700c03ffa362')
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

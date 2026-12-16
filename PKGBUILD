# Maintainer: Robin Trioux <robin@trioux.eu>

pkgname=mistral-vibe-bin
pkgver=3.2.4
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
source_x86_64=("https://files.pythonhosted.org/packages/fc/2b/b39fedd6f7aa590f76bb10d38ac33b3ec945b0e8dc4ed0b8baa6be3a1b57/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl")
source_aarch64=("https://files.pythonhosted.org/packages/9d/8e/c0a1e0dc4876a7d42d12c90357dfc8d64ca494f23e394adcb40e0486c136/mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl")
sha256sums_x86_64=('7f901613cda38911016e3fc1d7bab641830e184ed9961368ed6bae587285d05a')
sha256sums_aarch64=('d1bc1f13a3281b94fea5bcda7d4f931f292caaf88b74ad39118f66849f74371d')
noextract=("mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_x86_64.whl"
           "mistral_vibe-${pkgver}-cp312-abi3-manylinux_2_28_aarch64.whl")

package() {
    # The wheel ships entry_points.txt (vibe, vibe-acp, vibe-app-server):
    # python-installer generates the /usr/bin scripts, including /usr/bin/vibe,
    # which imports vibe.cli.launcher:main and execs vibe/_bin/vibe-rs.
    # No manual script assembly is needed anymore.
    # Glob on ${pkgver}: src/ may still hold wheels from a previous version
    # (makepkg does not clean it), which would make installer abort with
    # FileExistsError when re-writing the entry points.
    python -m installer --destdir="$pkgdir" "${srcdir}"/mistral_vibe-${pkgver}-*.whl
}

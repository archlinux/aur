# Maintainer: lucas007 <lucaszhou007@163.com>
#
# Unsloth full stack (library + CLI + Studio) on the ROCm python stack.
# The upstream PyPI wheel already contains the Studio backend, the CLI and a
# production-built frontend dist (45 MiB) -- no npm/rust/oxc source rebuild is
# needed. We install that wheel into the system Python and satisfy its runtime
# deps with the ROCm virtual bundles and Arch python-* packages.
#
# torch/ROCm come from virtual packages the user picks at install time:
#   python-pytorch-rocm-arch-bundle / python-rocm-arch-bundle
# The three cpp runtimes are independent packages providing virtual names:
#   unsloth-llama.cpp / unsloth-whisper.cpp / unsloth-audio.cpp
#
# This package owns a dedicated system user (unsloth, /var/lib/unsloth) and a
# system-level unit; it never reads or modifies a legacy ~/.unsloth install.
# An alternative per-user unit (~/.local/share/unsloth, full access to the
# user's own home) is shipped alongside; enable one instance or the other.

pkgname=unsloth-rocm-git
# pkgver is the upstream PyPI version verbatim; pre_build_script writes it from
# the release nvchecker finds, so it can never drift from _wheelver. Earlier
# releases carried a self-generated 2026.12.8.r19258.g885697a, which vercmp
# sorts ABOVE the plain 2026.12.8; epoch=1 makes this switch a valid upgrade
# and keeps every future PyPI bump monotonic on its own.
epoch=1
pkgver=2026.12.8
_wheelver=2026.12.8
pkgrel=2
pkgdesc='2x faster LLM fine-tuning + Studio web UI (Unsloth full stack, ROCm python stack)'
arch=('any')
url='https://github.com/unslothai/unsloth'
license=('AGPL-3.0-only' 'Apache-2.0' 'MIT' '0BSD' 'BSD-2-Clause' 'BSD-3-Clause'
         'CC0-1.0' 'ISC' 'MIT-0' 'Unicode-3.0' 'Unlicense' 'Zlib'
         'Apache-2.0 WITH LLVM-exception OR BSL-1.0')
options=('!strip' '!debug')
depends=(
  'python'
  'python-pytorch-rocm-arch-bundle'
  'python-rocm-arch-bundle'
  'python-unsloth-zoo'
  'python-transformers'
  'python-tokenizers'
  'python-datasets'
  'python-accelerate'
  'python-peft'
  'python-trl'
  'python-huggingface-hub'
  'python-numpy'
  'python-packaging'
  'python-psutil'
  'python-tqdm'
  'python-protobuf'
  'python-sentencepiece'
  'python-einops'
  'python-pillow'
  'python-requests'
  'python-yaml'
  'python-safetensors'
  'python-msgspec'
  'python-filelock'
  'python-regex'
  'python-typing_extensions'
  'python-certifi'
  'python-typer'
  'python-json5'
  'python-rich'
  'python-pydantic'
  'python-nest-asyncio'
  'python-click'
  'python-jinja'
  'python-structlog'
  'python-fastapi'
  'python-httpx'
  'python-starlette'
  'uvicorn'
  'python-websockets'
  'python-multipart'
  'python-pyjwt'
  'python-cryptography'
  'python-aiofiles'
  'python-fastmcp'
  'python-av'
  'python-matplotlib'
  'python-pandas'
  'python-pymupdf'
  'python-docx'
  'python-markdown-it-py'
  'python-urllib3'
  'python-hf-xet'
  'diceware'
  'nodejs>=22.12'
  'unsloth-llama.cpp'
  'unsloth-whisper.cpp'
  'unsloth-audio.cpp'
)
makedepends=('python-installer' 'python-wheel')
optdepends=(
  'git: clone external repositories for GGUF conversion and Studio workflows'
  'python-ddgs: web search in Studio'
  'python-gguf: GGUF metadata and model export in Studio'
  'python-sqlite-vec: accelerated local vector search in Studio'
  'python-soundfile: audio processing in Studio'
  'python-torchcodec: audio model loading'
  'python-boto3: S3 datasets in Studio'
  'python-openai: OpenAI-backed synthetic data generation'
  'python-wandb: experiment tracking'
)
provides=("python-unsloth=$pkgver")
conflicts=('python-unsloth')
backup=('etc/unsloth-studio/env')
source=(
  "unsloth-$_wheelver-py3-none-any.whl::https://files.pythonhosted.org/packages/ce/9d/c713843711464f13af982df753fa76a35e16f3c310b3dbb0585f53702cd4/unsloth-2026.12.8-py3-none-any.whl"
  'unsloth-studio.service'
  'unsloth-studio.user.service'
  'unsloth-studio.sysusers'
  'unsloth-studio.tmpfiles'
  'unsloth-studio.env'
)
sha256sums=('a9e7a80ecd17e90074736fe523ec558260be43bcb8c99e2ee1b9d7626d6b964c'
            '9ff5f9e0dedacc90ebacfa2aec1125416ef57c7832c233358d417e46f58d0155'
            '6f21621a80cb537c992d4660ddc641684015caccfd73180165c0dbf06f66db75'
            'd7461d6db19c6cb0535b1288c7264957fe30a56b94819d25298cdefc0bc80c29'
            '3de8daca202c82a984ebe7195ee811de20b5c346015b8badc4afbfd0fd6e9fbe'
            'ae19ec36df06497e1ce2ad4f4d7008e76278889e0f2db7984a8d5754617cecc5')

package() {
  python -m installer --compile-bytecode=1 --destdir="$pkgdir" \
    "$srcdir/unsloth-$_wheelver-py3-none-any.whl"

  # The wheel bundles its license under dist-info; also expose it at the
  # conventional Arch location for namcap / distro tooling.
  local _licdir="$pkgdir/usr/share/licenses/$pkgname"
  install -dm755 "$_licdir"
  python - "$srcdir/unsloth-$_wheelver-py3-none-any.whl" "$_licdir/LICENSE" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    name = next(n for n in z.namelist() if n.endswith('dist-info/licenses/LICENSE'))
    open(sys.argv[2], 'wb').write(z.read(name))
PY
  # Studio is AGPL-3.0; upstream ships the full text in the source tree.
  curl -fsSL "https://raw.githubusercontent.com/unslothai/unsloth/v0.1.934-beta/studio/LICENSE.AGPL-3.0" \
    -o "$_licdir/LICENSE.AGPL-3.0" || true

  # Dedicated system user + system-level service (isolated from ~/.unsloth).
  install -Dm644 "$srcdir/unsloth-studio.sysusers" \
    "$pkgdir/usr/lib/sysusers.d/unsloth-studio.conf"
  install -Dm644 "$srcdir/unsloth-studio.tmpfiles" \
    "$pkgdir/usr/lib/tmpfiles.d/unsloth-studio.conf"
  install -Dm644 "$srcdir/unsloth-studio.service" \
    "$pkgdir/usr/lib/systemd/system/unsloth-studio.service"
  # Same unit name in the user scope so users choose isolation vs. their own
  # home by enabling the system or the user instance.
  install -Dm644 "$srcdir/unsloth-studio.user.service" \
    "$pkgdir/usr/lib/systemd/user/unsloth-studio.service"
  install -Dm644 "$srcdir/unsloth-studio.env" \
    "$pkgdir/etc/unsloth-studio/env"
}

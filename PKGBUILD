# Maintainer: lucas007 <lucaszhou007@163.com>
#
# -bin variant of python-unsloth-zoo, installing the prebuilt PyPI wheel of
# unsloth_zoo. The plain python-unsloth-zoo pkgbase on AUR is actively
# maintained by Smoolak and cannot be overwritten; this package owns the
# '-bin' name, provides the real one for dependents, and is updated from PyPI
# by this repo's lilac pipeline so it stays aligned with unsloth-rocm-git.
#
# Deliberate differences from the AUR package (same as the umbrella shadow):
#  - PyPI releases instead of a GitHub commit: no daily HEAD churn, and the
#    version tracks unsloth's PyPI wheel (Requires-Dist unsloth_zoo>=2026.12.7).
#  - torch/triton are unversioned so the ROCm bundle satisfies them instead
#    of pulling the official CUDA torch into the transaction.
#  - torchao, hf_transfer, cut_cross_entropy, tyro and torchvision are
#    optdepends: their imports are guarded/lazy in upstream code, so they are
#    not needed for `import unsloth_zoo` or `import unsloth`.
#  - no upstream test suite/check(): this package only installs the wheel.
pkgname=python-unsloth-zoo-bin
_pkgname=unsloth_zoo
pkgver=2026.12.11
pkgrel=1
pkgdesc='Utility functions for Unsloth fine-tuning framework (prebuilt PyPI wheel)'
arch=('any')
url='https://github.com/unslothai/unsloth-zoo'
# LGPL-3.0-or-later (upstream), MIT (vendored fla), Apache-2.0 (vendored
# vllm), BSD-3-Clause (vendored attn_gym).
license=('LGPL-3.0-or-later' 'MIT' 'Apache-2.0' 'BSD-3-Clause')
depends=(
  'python'
  # Unversioned on purpose: resolves to the injected python-pytorch-rocm-*
  # provide in the lilac chroot / ROCm host.
  'python-pytorch'
  'python-triton'
  'python-numpy'
  'python-einops'
  'python-packaging'
  'python-psutil'
  'python-tqdm'
  'python-protobuf'
  'python-pillow'
  'python-regex'
  'python-typing_extensions'
  'python-filelock'
  'python-sentencepiece'
  'python-transformers'
  'python-datasets'
  'python-accelerate'
  'python-peft'
  'python-trl'
  'python-huggingface-hub'
  'python-msgspec'
  'python-certifi'
  'python-requests'
  'python-safetensors'
)
makedepends=('python-installer')
optdepends=(
  'git: clone llama.cpp for GGUF model conversion'
  'python-bitsandbytes: 4-bit/8-bit quantization and LoRA merging'
  'python-cut-cross-entropy: fused linear cross-entropy loss'
  'python-fastapi: diffusion-studio HTTP service'
  'python-hf-transfer: faster Hugging Face downloads'
  'python-torchao: torchao quantization/FP8 kernels'
  'python-torchvision: torchvision video reader'
  'python-tyro: typed CLI helpers'
  'uvicorn: diffusion-studio HTTP service'
)
provides=("python-unsloth-zoo=$pkgver")
conflicts=('python-unsloth-zoo')
source=(
  "${_pkgname}-2026.12.11-py3-none-any.whl::https://files.pythonhosted.org/packages/93/f2/3ed4b8ae5e4bca8b5e95e1bd09915280793279c1a93fc257d775547eb1bb/unsloth_zoo-2026.12.11-py3-none-any.whl"
)
sha512sums=('165a8b84d011473584857f5ffd119118488d7d18b66cc6554476247c468e983dcea257b78e2e2496ca4609132f94d0a9a50735c4640f3d535a51eeac7dadaf6c')

package() {
  cd "$srcdir"
  python -m installer --destdir="$pkgdir" \
    "${_pkgname}-${pkgver}-py3-none-any.whl"

  local _sitelib
  _sitelib="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  local _licdir="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 \
    "$pkgdir$_sitelib/${_pkgname}-${pkgver}.dist-info/licenses/LICENSE" \
    "$_licdir/LICENSE"

  # The wheel omits the plain-text files under unsloth_zoo/_vendored; their
  # contents (newline-normalized) are mirrored in _vendored/_licenses.py.
  python - "$srcdir/${_pkgname}-${pkgver}-py3-none-any.whl" "$_licdir" <<'PY'
import ast
import pathlib
import sys
import zipfile

wheel = sys.argv[1]
licdir = pathlib.Path(sys.argv[2])
with zipfile.ZipFile(wheel) as zf:
    source = zf.read("unsloth_zoo/_vendored/_licenses.py").decode()
constants = {}
for node in ast.parse(source).body:
    if (isinstance(node, ast.Assign)
            and isinstance(node.targets[0], ast.Name)
            and isinstance(node.value, ast.Constant)):
        constants[node.targets[0].id] = node.value.value
files = {
    "NOTICE": "NOTICE",
    "FLA_LICENSE": "fla-LICENSE",
    "FLA_MANIFEST": "fla-MANIFEST",
    "VLLM_LICENSE": "vllm-LICENSE",
    "VLLM_MANIFEST": "vllm-MANIFEST",
    "ATTN_GYM_LICENSE": "attn_gym-LICENSE",
    "ATTN_GYM_MANIFEST": "attn_gym-MANIFEST",
}
for key, name in files.items():
    (licdir / name).write_text(constants[key], encoding="utf-8")
PY
}

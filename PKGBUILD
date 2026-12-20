# Maintainer: lucas007 <lucaszhou007@163.com>
#
# ExLlamaV3 on the ROCm Python stack. Upstream publishes a device-agnostic
# pure-Python wheel on PyPI; the C++/HIP extension is JIT-compiled on first
# import against the installed torch. Installing that wheel avoids baking any
# GPU architecture or ROCm version into a distributed package, so the same
# PKGBUILD works for every RDNA card the user picks at install time.
#
# GPU stack comes from virtual packages the user picks at install time:
#   python-pytorch-rocm-arch-bundle  (provides python-pytorch, triton, ...)
#   python-rocm-arch-bundle          (ROCm SDK wheels / libraries)
# The JIT needs the ROCm development headers (hipBLAS etc.). On Arch those
# come from the distribution's rocm-hip-sdk; upstream's pip-only rocm[devel]
# path is deliberately not used here.
#
# NOTE (upstream limitation): ExLlamaV3's ROCm kernels require wave32
# execution, so only RDNA cards (gfx10 and newer) are supported. CDNA parts
# such as the MI210/MI250 (gfx90a, wave64) are rejected by upstream at import
# time. See exllamav3/util/arch_list.py in the source tree.

pkgname=exllamav3-rocm
_wheelname=exllamav3
pkgver=1.7.5
pkgrel=1
pkgdesc='Local LLM inference and EXL3 quantization library (ROCm Python stack)'
arch=('x86_64')
url='https://github.com/turboderp-org/exllamav3'
license=('MIT')
depends=(
  'python>=3.10'
  # Virtual meta packages: any python-pytorch-rocm-<arch> / python-rocm-<arch>
  # implementation satisfies these; the user chooses at install time.
  'python-pytorch-rocm-arch-bundle'
  'python-rocm-arch-bundle'
  # JIT build toolchain / ROCm development headers (hipBLAS, HIP runtime).
  'rocm-hip-sdk'
  'ninja'
  # Upstream [project].dependencies, all resolved through Arch packages.
  'python-numpy'
  'python-tokenizers'
  'python-rich'
  'python-typing_extensions'
  'python-safetensors'
  'python-pillow'
  'python-yaml'
  'python-marisa-trie'
  'python-pydantic'
  'python-llguidance'
)
makedepends=('python-installer' 'python-wheel')
optdepends=(
  # Upstream [project.optional-dependencies].eval / examples plus guarded /
  # on-demand imports that namcap flags statically but the library falls back
  # from (psutil: available-RAM heuristic; accelerate: HF -gs device-map split).
  'python-transformers: HF chat templates, Transformers-plugin integration (eval extra)'
  'python-psutil: available-RAM heuristic fallback (util/memory.py)'
  'python-accelerate: HF -gs split device-map planning (util/hf_util.py)'
  'python-datasets: evaluation scripts (eval extra)'
  'python-matplotlib: evaluation plots (eval extra)'
  'python-pandas: evaluation tables (eval extra)'
  'python-seaborn: evaluation plots (eval extra)'
  'python-tabulate: evaluation tables (eval extra)'
  'python-gguf: GGUF model evaluation (eval extra)'
  'python-requests: example scripts (examples extra)'
)
provides=(exllamav3 python-exllamav3)
conflicts=(exllamav3 python-exllamav3)
source=(
  "exllamav3-$pkgver-py3-none-any.whl::https://files.pythonhosted.org/packages/76/19/a18d69bbe91624d4885af4f5134e4eab0793a1d77d312bd2dd230f924c9e/exllamav3-1.7.5-py3-none-any.whl"
)
sha512sums=('ee2bce5e427a7b47c5c745dd4c2287c45facfe7dc13ec2cb596a660403df8b8488884a0bab26d39079cb055713c27b3be32494b75f4502ec6974341ea8c9e77f')

package() {
  python -m installer --compile-bytecode=1 --destdir="$pkgdir" \
    "$srcdir/exllamav3-$pkgver-py3-none-any.whl"

  # Upstream license is bundled in the wheel's dist-info; expose it at the
  # conventional Arch location too.
  local _licdir="$pkgdir/usr/share/licenses/$pkgname"
  install -dm755 "$_licdir"
  python - "$srcdir/exllamav3-$pkgver-py3-none-any.whl" "$_licdir/LICENSE" <<'PY'
import sys, zipfile
with zipfile.ZipFile(sys.argv[1]) as z:
    name = next(n for n in z.namelist()
                if n.endswith('dist-info/licenses/LICENSE'))
    open(sys.argv[2], 'wb').write(z.read(name))
PY
}

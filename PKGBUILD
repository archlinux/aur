# Maintainer: lucas007 <lucaszhou007@163.com>
#
# LongCap inference code (https://github.com/jctian98/longcap-code) ported to
# the AMD ROCm python stack (gfx90a / MI210 by default, other gfx targets via
# the corresponding python-pytorch-rocm-<arch> / python-vllm-rocm-<arch>
# implementations). Upstream is CUDA 13.0-only (torch==2.11.0+cu130,
# vllm==0.26.0, flashinfer-python==0.6.14, Python <3.13) and has no ROCm
# support, so `rocm.patch` drops the CUDA-only pins/environment probe and
# relaxes the Python ceiling to Arch's interpreter. The wheel is installed
# into the system python like funasr/mineru; ROCm torch/vllm come from the
# declared Arch dependencies. Model weights are NOT bundled: download them
# from Hugging Face separately. The vLLM general-plugin entry point is
# installed with the wheel and registered inside EngineCore automatically.
# triton_block_ptr_compat.py + sitecustomize.py ship a small compatibility
# shim: ROCm's Triton 3.9 removed tl.make_block_ptr, which vLLM's bundled FLA
# GDN kernels still call, so inference fails to compile. The shim restores the
# API in pure Python (adapted from SGLang/NVIDIA Megatron-LM, Apache-2.0) and
# is loaded at interpreter startup so vLLM's spawned EngineCore workers get
# it too. It is a no-op on Triton versions that still provide block pointers.

_commit='2cf85f44a14aebcb50e0f3075ecaacaefcb47570'
pkgname=longcap-code-rocm-git
pkgver=0.1.0.rc4.r1.g2cf85f4
pkgrel=4
pkgdesc='Hour-scale timestamped audio captioning and diarization (LongCap inference code, ROCm port)'
arch=('any')
url='https://github.com/jctian98/longcap-code'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-rocm-arch-bundle'
  'python-vllm-rocm-arch-bundle'
  'python-rocm-gfx90a'
  'python-transformers'
  'python-tokenizers'
  'python-numpy'
  'python-soundfile'
  'python-httpx'
  'python-safetensors'
  'python-fastapi'
  'uvicorn'
  'python-multipart'
  'python-pydantic'
  'python-huggingface-hub'
  'libsndfile'
)
makedepends=('git' 'python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=(
  "longcap-code::git+https://github.com/jctian98/longcap-code.git#commit=$_commit"
  rocm.patch
  triton_block_ptr_compat.py
  sitecustomize.py
)
sha512sums=('SKIP'
            '74655b3fc372adf5c6dbff21cbfc84fea82712e5cf277c2779afac1fbfec3a69472d2fda50dbe0e54225f0343c1864be028c08075b5269c57ff07fd1d315d04e'
            '74361120426f34c4b655e9057096717c75b7f75cc8943303fdb87abf79c98e90a8b6864de8ade4742e4b30ff7b38b4d8787cf7981fe457acfd2c326d73c72062'
            '0542797f2a8322294414ee25edf4d2be754a5dd5645422c8a1af2e693328a5bee2e8c7821c129db5f32c1eea6fa440dba77438e0d0476a76340ed45b911d4074')

pkgver() {
  cd "$srcdir/longcap-code"
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 2>/dev/null |
    sed 's/^v//;s/-rc\./.rc/;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf 'r%s.g%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$srcdir/longcap-code"
  patch -p1 -i "$srcdir/rocm.patch"
}

build() {
  cd "$srcdir/longcap-code"
  python -m build --wheel --no-isolation
}

package() {
  cd "$srcdir/longcap-code"
  python -m installer --compile-bytecode=1 --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
  install -Dm644 docs/THIRD_PARTY_NOTICES.md \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
  # Triton 3.9 compatibility shim for vLLM's FLA GDN kernels. Installed into
  # the system site-packages so both the system `longcap` entry point and any
  # --system-site-packages venv inherit it, including spawned EngineCore
  # workers. No-op unless tl.make_block_ptr is the removed stub.
  local _site="$pkgdir/usr/lib/python3.14/site-packages"
  install -Dm644 "$srcdir/triton_block_ptr_compat.py" "$_site/triton_block_ptr_compat.py"
  install -Dm644 "$srcdir/sitecustomize.py" "$_site/sitecustomize.py"
  install -Dm644 "$srcdir/triton_block_ptr_compat.py" \
    "$pkgdir/usr/share/licenses/$pkgname/triton_block_ptr_compat.py"
}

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

_commit='2cf85f44a14aebcb50e0f3075ecaacaefcb47570'
pkgname=longcap-code-rocm-git
pkgver=0.1.0.rc4.r1.g2cf85f4
pkgrel=3
pkgdesc='Hour-scale timestamped audio captioning and diarization (LongCap inference code, ROCm port)'
arch=('any')
url='https://github.com/jctian98/longcap-code'
license=('Apache-2.0')
depends=(
  'python'
  'python-pytorch-rocm-gfx90a'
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
)
sha512sums=('SKIP'
            '74655b3fc372adf5c6dbff21cbfc84fea82712e5cf277c2779afac1fbfec3a69472d2fda50dbe0e54225f0343c1864be028c08075b5269c57ff07fd1d315d04e')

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
}

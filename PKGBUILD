# Maintainer: sunnysab <i@sunnysab.cn>
#
# Upstream ships one fatbin tarball per CUDA driver generation: cu134 (CUDA
# 13.0+ driver) and cu128 (CUDA 12.8+ driver fallback). This package tracks
# cu134, the L2-hints build; `nvidia-smi` reports the driver's CUDA version.
pkgname=seppia-bin
pkgver=0.6.4
pkgrel=1
pkgdesc="Bare-metal C++20/CUDA LLM inference engine for Qwen4-35B-A3B and Inkling-2-Mini"
arch=('x86_64')
url="https://github.com/sfumato-ai/seppia"
license=('custom:BUSL-1.1')
options=('!debug')
depends=('glibc' 'gcc-libs')
optdepends=('nvidia-utils: CUDA driver runtime')
# The tarball carries its own libcudart and libcublasLt, so no CUDA package is
# needed at build or run time. Its asset name has no version either: prefix it
# with $pkgver so two releases cannot collide on one file name locally.
_cuda=cu134
_asset="seppia-linux-x86_64-$_cuda.tar.gz"
source=("$pkgver-$_asset::https://github.com/sfumato-ai/seppia/releases/download/v$pkgver/$_asset")
sha256sums=('f2d020f7b014dfe4aa290d131e0a9577c7f78486b6f1e937eb008bd12e88bc3c')

package() {
  # The binary's RUNPATH is $ORIGIN/../lib, so bin/ and lib/ keep their
  # relative layout under /usr/lib/seppia and the symlink resolves into it.
  install -Dm755 "$srcdir/bin/seppia" "$pkgdir/usr/lib/seppia/bin/seppia"
  install -d "$pkgdir/usr/lib/seppia/lib"
  install -m644 "$srcdir/lib/libcudart.so.13" "$srcdir/lib/libcublasLt.so.13" \
    "$pkgdir/usr/lib/seppia/lib/"
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  install -m644 "$srcdir/LICENSE" "$srcdir/THIRD_PARTY_NOTICES.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/"

  install -d "$pkgdir/usr/bin"
  ln -s ../lib/seppia/bin/seppia "$pkgdir/usr/bin/seppia"
}

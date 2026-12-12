# Maintainer: Martino Pilia <martino.pilia@proton.me>

pkgbase=cujpegxl-bin
pkgname=(cujpegxl-bin python-cujpegxl-bin)
pkgver=0.0.2
pkgrel=1
pkgdesc='CUDA GPU-accelerated JPEG XL encoder'
arch=(x86_64)
url='https://github.com/m-pilia/cujpegxl'
license=(BSD-3-Clause LicenseRef-NVIDIA-CUDA 'GPL-3.0-or-later WITH GCC-exception-3.1')
makedepends=(python python-installer)
# The static archive is kept because the shipped pkg-config and CMake files
# reference it.
options=(!debug staticlibs)
_sdk=cujpegxl-sdk-$pkgver-manylinux_2_28_x86_64.tar.gz
_wheel=cujpegxl-$pkgver-cp312-abi3-manylinux_2_28_x86_64.whl
source=("$url/releases/download/v$pkgver/$_sdk"
        "$url/releases/download/v$pkgver/$_wheel")
noextract=("$_sdk" "$_wheel")
sha256sums=('f51f6c564558a236471be9e16d7042b9fcdc884b370ce1958cc960d9ff7c1966'
            '198281751f480e84475c4e0f5dd21a8cd2db24f8f9691661a0ff388e14da6454')

package_cujpegxl-bin() {
  pkgdesc+=' (library, prebuilt)'
  depends=(glibc nvidia-utils)
  provides=("cujpegxl=$pkgver" libcujpegxl.so)
  conflicts=(cujpegxl)

  install -d "$pkgdir/usr"
  bsdtar -xf "$srcdir/$_sdk" --no-same-owner -C "$pkgdir/usr"
  mv "$pkgdir/usr/share/licenses/cujpegxl" "$pkgdir/usr/share/licenses/$pkgname"
}

package_python-cujpegxl-bin() {
  pkgdesc+=' (Python bindings, prebuilt)'
  depends=(glibc nvidia-utils python)
  provides=("python-cujpegxl=$pkgver")
  conflicts=(python-cujpegxl)
  license+=(MIT)

  python -m installer --destdir="$pkgdir" "$srcdir/$_wheel"

  local _site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
  install -d "$pkgdir/usr/share/licenses"
  ln -s "$_site_packages/cujpegxl-$pkgver.dist-info/licenses" "$pkgdir/usr/share/licenses/$pkgname"
}

pkgname=mingw-w64-mold
pkgver=1
pkgrel=1
arch=('any')
pkgdesc="MinGW wrapper for -fuse-ld=mold (mingw-w64)"
depends=('mold' 'mingw-w64-binutils')
license=("MIT")
url="http://fedoraproject.org/wiki/MinGW"
source=("mingw-mold.sh")
sha256sums=('SKIP')

_architectures=${MINGW_W64_ARCHS:-x86_64-w64-mingw32}

package() {
  for _arch in ${_architectures}; do
    install -d "${pkgdir}"/usr/${_arch}/bin
    install -m 755 mingw-mold.sh "${pkgdir}"/usr/${_arch}/bin/mold
    pushd "${pkgdir}"/usr/${_arch}/bin
    ln -s mold ld.mold
    popd
  done
}

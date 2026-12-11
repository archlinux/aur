# Maintainer: Filippo Falezza <filippo dot falezza at outlook dot it>

pkgname='azure2'
_pkgname="Azure2"
pkgver=v2.0.r10.gca2bb48
pkgrel=1
pkgdesc='Bayesian R-Matrix Inference Code'
url='https://azure2dev.github.io/AZURE2'
provides=('azure2')
arch=('any')
makedepends=(
  'root'
  'qt5-base'
  'qwt-qt5'
  'git'
  'cmake'
)
source=(
  "Azure2::git+https://github.com/AZURE2DEV/AZURE2.git"
  "FindQwt.patch"
  )
sha256sums=(
  'SKIP'
  'ecf675c5201fcc15cfc09dc4d33fcf9b32e74657211af98514a9677b2df33a95'
)

#The sources are to be provided manually as the package is not public

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${srcdir}/${_pkgname}"
  patch -Np0 < ../FindQwt.patch
}

build() {
  echo "If this fails, try running cmake by hand, compile with make and then re-run makepkg\n"
  cd "${srcdir}/${_pkgname}"
  mkdir -p build
  cd build
  cmake -DCMAKE_BUILD_TYPE=Release -DUSE_QWT=ON -DBUILD_GUI=ON -DUSE_API=ON -DCMAKE_INSTALL_PREFIX=/opt/Azure2 "${srcdir}/${_pkgname}"
  make

  cd "${srcdir}"
  echo "export PATH=\$PATH:/opt/AZURE2/bin" > Azure2.sh

}

package() {
  cd "${srcdir}/${_pkgname}/build"
  make DESTDIR="${pkgdir}" install
 # install -Dm755 src/Azure2 "${pkgdir}/opt/AZURE2/bin/AZURE2"
 # ln -s "${pkgdir}/opt/AZURE2/bin/AZURE2" "${pkgdir}/opt/AZURE2/bin/azure2"
 # install -Dm644 coul/src/libcoul.a "${pkgdir}/opt/AZURE2/lib/libcoul.a"
 # install -Dm644 gui/src/libAZURESetup.a "${pkgdir}/opt/AZURE2/lib/libAZURESetup.a"
 # install -Dm755 "${srcdir}/Azure2.sh" "${pkgdir}/etc/profile.d/Azure2.sh"
}

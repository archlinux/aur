# Contributor: Calogero e Angelo Scarnà <info@codelinsoft.it>
# Update and change name fabariagest to fabaria_gest
pkgname=fabaria
#_pkgname=fabariagest
pkgver=3.0.0
pkgrel=1
pkgdesc="Gestionale aziendale." 
url="https://www.codelinsoft.it/sito/2013-11-17-17-56-34/fabariagest.html"
arch=('x86_64')
depends=('qt5-base' 'qt5-connectivity' 'qt5-declarative' 'qt5-graphicaleffects' 'qt5-multimedia' 'qt5-svg' 'qt5-tools'  'qt5-translations' 'qt5-websockets' 'qt5-x11extras' 'qt5-xmlpatterns' 'mariadb' 'cmake' 'zlib' 'nspr' 'lsb-release' )
license=(LGPL)
source=('https://github.com/kratos83/FabariaGest/archive/refs/tags/v3.0.0.zip')
md5sums=("c5022b809663d67dd57ef78c97a9a665937e5e9b065108c1ad9b635d36829260")

build() {

cd "${srcdir}/FabariaGest-${pkgver}"
cmake -DCMAKE_INSTALL_PREFIX=/usr
make -j$(nproc)
}

package() {
cd ${srcdir}/FabariaGest-${pkgver}
make DESTDIR=$pkgdir install
}


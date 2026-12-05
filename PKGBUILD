# Contributor: Calogero e Angelo Scarnà <info@codelinsoft.it>
# Update and change name fabariagest to fabaria_gest
pkgname=fabaria
#_pkgname=fabariagest
pkgver=3.0.1
pkgrel=1
pkgdesc="Gestionale aziendale." 
url="https://codelinsoft.it/fabariagest/"
arch=('x86_64')
depends=('qt5-base' 'qt5-connectivity' 'qt5-declarative' 'qt5-graphicaleffects' 'qt5-multimedia' 'qt5-svg' 'qt5-tools'  'qt5-translations' 'qt5-websockets' 'qt5-x11extras' 'qt5-xmlpatterns' 'mariadb' 'cmake' 'zlib' 'nspr' 'lsb-release' )
license=(LGPL)
source=('https://github.com/kratos83/FabariaGest/archive/refs/tags/v3.0.1.zip')
md5sums=("SKIP")

build() {

cd "${srcdir}/FabariaGest-${pkgver}"
cmake -DCMAKE_INSTALL_PREFIX=/usr
make -j$(nproc)
}

package() {
cd ${srcdir}/FabariaGest-${pkgver}
make DESTDIR=$pkgdir install
}


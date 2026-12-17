# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='iPod sync tool for music and music videos'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.8' 'qt6-declarative>=6.8' 'qt6-dbusqml>=1.1.2' 'qt6-svg' 'libgpod' 'taglib>=2.0' 'sqlite' 'ffmpeg' 'glib2' 'udisks2')
provides=("iput=${pkgver}")
conflicts=('iput' 'iput-git')
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/iput-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('04fdf64b2f596d16b2b7feb9497b2d4a82d07751b730d6dfb0cee1b680bbc691')

package() {
    cp -a "${srcdir}/iput-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

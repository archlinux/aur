# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-bin
pkgver=0.1.3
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
sha256sums=('96ffcc6101b5af8a3cfb5a149262aedaad25a60df31dac0d1f0cf8e34ed6b63d')

package() {
    cp -a "${srcdir}/iput-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

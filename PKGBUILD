# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli-bin
pkgver=0.1.15
pkgrel=1
pkgdesc='iPod sync tool for music and music videos (CLI and daemon only)'
arch=('x86_64')
url='https://github.com/atmosphera-dev/iput'
license=('GPL-3.0-or-later')
depends=('qt6-base>=6.8' 'libgpod' 'taglib>=2.0' 'sqlite' 'ffmpeg' 'glib2' 'udisks2')
provides=('iput-cli')
conflicts=('iput' 'iput-bin' 'iput-git' 'iput-cli' 'iput-cli-git')
options=('!strip' '!debug')
source=("${url}/releases/download/v${pkgver}/iput-cli-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('54e538edd58005254113592f8ca068ca6b11d6e777318f1ad94d0b4ed51f5da0')

package() {
    cp -a "${srcdir}/iput-cli-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

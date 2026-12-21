# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli-bin
pkgver=0.1.14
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
sha256sums=('d812127120225216b7eef32c5a7dc11a311270edd68b51a4c27c5cb085fcec23')

package() {
    cp -a "${srcdir}/iput-cli-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

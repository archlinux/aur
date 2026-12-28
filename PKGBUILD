# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli-bin
pkgver=0.1.21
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
sha256sums=('ed55e48a8cb2c45e6004ded58a0f828985d508e82fc37c0cd80a3f11450c3f0d')

package() {
    cp -a "${srcdir}/iput-cli-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

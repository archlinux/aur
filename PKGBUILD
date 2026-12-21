# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli-bin
pkgver=0.1.16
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
sha256sums=('2722b9e2d6d1672bfaa207b4bc8080f34578b545e9a287edac5e98c6083e8da6')

package() {
    cp -a "${srcdir}/iput-cli-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

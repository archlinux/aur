# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=iput-cli-bin
pkgver=0.1.17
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
sha256sums=('3f0b441a7a6c322459adfff775d0da27e1fd0cad2789de5b21add5e7e1eb4e49')

package() {
    cp -a "${srcdir}/iput-cli-${pkgver}-linux-x86_64/usr" "${pkgdir}/"
}

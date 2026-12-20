# Maintainer: username227 {gfrank227 [at] gmail [dot] com}

pkgname=rhythmbox-session-restore
_foldername=sessionrestore
pkgver=1.4
pkgrel=1
pkgdesc="Continuous folder shuffle plugin for Rhythmbox"
arch=('x86_64')
url="https://github.com/username227/Rhythmbox-Session-Restore"
license=('GPL-3.0-or-later')
depends=('rhythmbox' 'libpeas' 'python-gobject')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('bbc9806d236ec0a1c0d30decc8092d24d9c4ae54af170dda700eb76e06bba883')

package() {
    cd "${srcdir}/Rhythmbox-Session-Restore-${pkgver}"
    install -Dm644 $_foldername/$_foldername.py -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
    install -Dm644 $_foldername/$_foldername.plugin -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
}

# Maintainer: username227 {gfrank227 [at] gmail [dot] com}

pkgname=rhythmbox-folder-shuffle
_foldername=foldershuffle
pkgver=2.0
pkgrel=2
pkgdesc="Continuous folder shuffle plugin for Rhythmbox"
arch=('x86_64')
url="https://github.com/username227/Rhythmbox-Folder-Shuffle"
license=('GPL-3.0-or-later')
depends=('rhythmbox' 'libpeas' 'python-gobject')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('588326bc6eb30874eecb8f7312914e53f1d44412a8c7b6c46fa6ccb3af8d363b')

package() {
    cd "${srcdir}/Rhythmbox-Folder-Shuffle-${pkgver}"
    install -Dm644 $_foldername/$_foldername.py -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
    install -Dm644 $_foldername/$_foldername.plugin -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
    install -Dm644 $_foldername/folder-shuffle.svg -t "$pkgdir/usr/lib/rhythmbox/plugins/$_foldername"
    install -Dm644 $_foldername/groupdeck.py -t "$pkgdir/usr/lib/rhythmbox/plugins/$_foldername"
}

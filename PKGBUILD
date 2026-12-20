# Maintainer: username227 {gfrank227 [at] gmail [dot] com}

pkgname=rhythmbox-track-shuffle
_foldername=trackshuffle
pkgver=1.1
pkgrel=1
pkgdesc="A replacement for Rhythmbox's native shuffle mode, with non-repeating track randomization, persistent playback order, and independent library browsing."
arch=('x86_64')
url="https://github.com/username227/Rhythmbox-Track-Shuffle"
license=('GPL-3.0-or-later')
depends=('rhythmbox' 'libpeas' 'python-gobject')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('ce667766feca1914f7d153bdc31ca07ae11a11cc0708ceb73bd92403a4cb8c25')

package() {
    cd "${srcdir}/Rhythmbox-Track-Shuffle-${pkgver}"
    install -Dm644 $_foldername/$_foldername.py -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
    install -Dm644 $_foldername/$_foldername.plugin -t "${pkgdir}/usr/lib/rhythmbox/plugins/$_foldername"
}

# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=ut2004-data-archiveorg
pkgver=3369
pkgrel=6
pkgdesc='Unreal Tournament 2004 ECE data from the OldUnreal DVD image'
arch=('any')
url='https://www.oldunreal.com/downloads/unreal-tournament-2004/full-game-installers/'
license=('LicenseRef-Proprietary')
makedepends=('libarchive' 'unshield')
optdepends=('ut2004-bin: native binaries to play the game')
provides=('ut2004-data')
conflicts=('ut2004-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md"
        "UT2004.ISO::https://files.oldunreal.net/UT2004.ISO")
noextract=("UT2004.ISO")
sha256sums=('f0fa03aa393615e2d616b09e4227ee64252cc0929330b08630b9993a79457586'
            'aed16f2d21d9212d07aa83c4ac14649bd365a260fa61f3f1348cbab5d25c9cfe'
            '43e9182ae20bcbc0f6f4588fee6c1b336c261f1465403118a1973b09b1a22541')

prepare() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh prepare
}

package() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh install "${pkgdir}"
}

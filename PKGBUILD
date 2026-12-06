# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=ut2004-data-gog
pkgver=3369
pkgrel=5
pkgdesc='Unreal Tournament 2004 ECE data from GOG'
arch=('any')
url='https://www.gog.com/game/unreal_tournament_2004_ece'
license=('LicenseRef-Proprietary')
makedepends=('innoextract')
optdepends=('ut2004-bin: native binaries to play the game')
provides=('ut2004-data')
conflicts=('ut2004-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md"
        "setup_unreal_tournament_2004_1.0_(18947).exe::gogdownloader://unreal_tournament_2004_ece/en1installer0"
        "setup_unreal_tournament_2004_1.0_(18947)-1.bin::gogdownloader://unreal_tournament_2004_ece/en1installer1")
noextract=("setup_unreal_tournament_2004_1.0_(18947).exe"
           "setup_unreal_tournament_2004_1.0_(18947)-1.bin")
sha256sums=('aff2807da64d2e96158951cc57bc141dad9d065fbed58cb1832a1e4510d44eef'
            '07dd3947846a74c1c59facc25842cca2f3d88b63753c14796e9fcbce3bfe7aba'
            '1f8712b4da90a22d822e4f2c2a4d841df2692be96d0f85f9064c6c77480c3b85'
            '81b6c1cf3931bf030d918461a134eff49921a0809cf215a6066639d0e6f0bf67')

# GOG installers: download them yourself (lgogdownloader or the website) and put
# them next to this PKGBUILD, or enable lgogdownloader in /etc/makepkg.conf:
#   DLAGENTS+=('gogdownloader::/usr/bin/lgogdownloader --download-file=%u -o %o')
DLAGENTS+=("gogdownloader::/usr/bin/echo ==> ERROR: GOG installer %u is missing; see the comment above this line in the PKGBUILD.")

prepare() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh prepare
}

package() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh install "${pkgdir}"
}

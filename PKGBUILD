# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=unreal-tournament-data-gog
pkgver=436
pkgrel=5
pkgdesc='Unreal Tournament 99 (GOTY) data from GOG'
arch=('any')
url='https://www.gog.com/game/unreal_tournament_goty'
license=('LicenseRef-Proprietary')
makedepends=('innoextract')
optdepends=('unreal-tournament-bin: native binaries to play the game')
provides=('unreal-tournament-data')
conflicts=('unreal-tournament-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md"
        "setup_ut_goty_2.0.0.5.exe::gogdownloader://unreal_tournament_goty/en1installer0")
noextract=("setup_ut_goty_2.0.0.5.exe")
sha256sums=('f428b26d8351d8316d9a16ae562e23ee09863cdd8193e9925c8cc07f566fdb78'
            'de695f7d601b66414d8834a61ba76ff43ae329f0f6b70dfe48b129de8b912359'
            '4cc257d54d97659c5062f2bf186d0a8c6959561d11e42d8fcf2eac07f1926803')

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

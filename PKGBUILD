# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=unreal-tournament-data-steam
pkgver=436.b252076
true && pkgrel=5
pkgdesc='Unreal Tournament 99 (GOTY) data from Steam'
arch=('any')
url='https://store.steampowered.com/app/13240/Unreal_Tournament_Game_of_the_Year_Edition/'
license=('LicenseRef-Proprietary')
makedepends=('steamcmd' 'python')
optdepends=('unreal-tournament-bin: native binaries to play the game')
provides=('unreal-tournament-data')
conflicts=('unreal-tournament-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md")
sha256sums=('2f0688522b687fbfe396dde742cd9cd7075d76726faf4985f6e2126f6faf0cc0'
            '06f76ba34886b6b1ab05b830a20ad82ce94337f9a15cd7a17a6ffa2bdbfa53e3')

# The version comes from the Steam download: <game version>.b<Steam build ID>.
pkgver() {
    cat "${srcdir}/work/meta/version"
}

prepare() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh prepare
}

package() {
    PT_SRCDIR="${srcdir}" PT_WORK="${srcdir}/work" bash build.sh install "${pkgdir}"
}

# Generated from https://github.com/jm2/game-packages
# Maintainer: John-Michael Mulesa <jmulesa at gmail dot com>

pkgname=ut2004-data-steam
pkgver=3369.b252075
true && pkgrel=5
pkgdesc='Unreal Tournament 2004 ECE data from Steam'
arch=('any')
url='https://store.steampowered.com/app/13230/Unreal_Tournament_2004_Editors_Choice_Edition/'
license=('LicenseRef-Proprietary')
makedepends=('steamcmd' 'python')
optdepends=('ut2004-bin: native binaries to play the game')
provides=('ut2004-data')
conflicts=('ut2004-data')
options=('!strip' '!debug' 'emptydirs')
source=("build.sh"
        "README.md")
sha256sums=('17e9171bdbb218beafe70142cca3a9abe3c3ff1049549bf233b3c001007ce1b7'
            '58edfdf08a585f48f3579490e70cde4510610b343a93ca49dbe2a5684c43b04c')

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

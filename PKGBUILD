#
# Arch Linux PKGBUILD for lockmgr 
# This builds the latest release tag.
# git HEAD is also well tested.
#
# Maintainer: Gene C <arch@sapience.com>
# Contributor: 
# 
pkgname='python-lockmgr'
pkgdesc='Python Lock Manager Class'
_gitname='lockmgr'

pkgver="2.4.0"
pkgrel=1
url="https://github.com/gene-git/lockmgr"

provides=(lockmgr=$pkgver)
conflicts=(lockmgr)
replaces=(lockmgr)


arch=(any)
license=(GPL-2.0-or-later)

# To build docs uncommont sphinx/texlive
depends=(
    'python>3.14' 
)
makedepends=(
    'git'
    'meson'
    'meson-python'
    'rsync' 
)
# Used by package : mkpkg
_mkpkg_depends=(
    'python>minor'
)


#
# Verifying Signed Tag
#   Add arch@sapience.com key to keyring then use the source line with "?signed"
#   Key available via keys/pgp, WKD or dowload from https://www.sapience.com/tech
#   Note that upstream release procedure requires every tagged release have new tag
#
validpgpkeys=( '7CCA1BA66669F3273DB52678E5B81343AB9809E1')   # Gene C

#source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}?signed")
source=("git+https://github.com/gene-git/${_gitname}#tag=${pkgver}")
sha512sums=('d11a59554784e39a2a5886a6f91de3580c570c86cf2a4949ac0e7accd2fce38abbb343cbc70cbb80e16c857c60a508d132fb4c0737ebf38c7feb76504ccac84d')

build() {
    cd "${_gitname}"

    echo "------------------"
    echo "  building"
    echo "------------------"
    ./scripts/do-build
}

check() {
    cd "${_gitname}"
    echo "------------------"
    echo "  tests"
    echo "------------------"
    ./scripts/run-tests
}

package() {
    cd "${_gitname}"
    echo "------------------"
    echo "  packaging"
    echo "------------------"

    ./scripts/do-install ${pkgdir}
}

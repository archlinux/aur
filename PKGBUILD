# Maintainer: Christopher Patrick Fair <christopherpatrickfair@gmail.com>
pkgname=newscid-bin
pkgver=2.4.0
pkgrel=1
pkgdesc="Chess Information Database (Scid v4 compatible) — prebuilt binary"
arch=('x86_64')
url="https://github.com/chrisfair/newscid"
license=('GPL-3.0-or-later')
depends=('gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
optdepends=(
    'stockfish: strong default UCI chess engine'
    'fruit: legacy UCI chess engine'
    'scid: legacy database tools (tcscid)'
)
provides=('newscid')
conflicts=('newscid')
options=('!strip')
validpgpkeys=('72258688D0C74A460621B38B0EBAF09296D92C11')
source_x86_64=(
    "https://github.com/chrisfair/newscid/releases/download/v${pkgver}/newscid-${pkgver}-${pkgrel}-linux-x86_64.tar.gz"
    "https://github.com/chrisfair/newscid/releases/download/v${pkgver}/newscid-${pkgver}-${pkgrel}-linux-x86_64.tar.gz.asc"
)
sha256sums_x86_64=(
    'dfa31cc9b6b1c41730cd96c9d3f76a2b4a6dc3df1c11f70d891840576141a291'
    'SKIP'
)

package() {
    cp -a "${srcdir}/usr" "${pkgdir}/usr"
}

# Maintainer: bodhi.zazen
pkgname=fortune-mod-blue-cliff
pkgver=1.0.2
pkgrel=1
pkgdesc="The Blue Cliff Record (Hekiganroku / Biyan Lu) kōans and commentary reader for fortune-mod"
arch=('any')
url="https://gitlab.com/bodhi.zazen/blue-cliff-record"
license=('GPL-3.0-or-later')
depends=('fortune-mod' 'python' 'tk' 'poppler')
optdepends=(
    'zenity: alternative plain-text dialog frontend'
    'noto-fonts-cjk: CJK brush-serif rendering for 碧巌録 header'
)
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/blue-cliff-record-v$pkgver.tar.gz")
sha256sums=('2e728d0c97933432b6121502edecf09c0830fb5a10d8175d2eacc15ac718ca3e')

package() {
    cd "$srcdir/blue-cliff-record-v$pkgver"

    install -Dm755 build_bluecliff.py "$pkgdir/usr/bin/build_bluecliff.py"
    install -Dm755 blue-cliff-yad "$pkgdir/usr/bin/blue-cliff"
    install -Dm755 blue-cliff-zenity "$pkgdir/usr/bin/blue-cliff-zenity"

    sed 's|Exec=.*|Exec=/usr/bin/blue-cliff|' \
        blue-cliff-yad.desktop > blue-cliff.desktop.pkg
    install -Dm644 blue-cliff.desktop.pkg "$pkgdir/usr/share/applications/blue-cliff.desktop"
}

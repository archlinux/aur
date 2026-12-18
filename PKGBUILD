# Maintainer: bodhi.zazen
pkgname=fortune-mod-blue-cliff
pkgver=1.0.1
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
sha256sums=('cd3c968e2a7c5b87bcd59d9dfd053e139192a155c06d54a27b01182129cf9a1b')

package() {
    cd "$srcdir/blue-cliff-record-v$pkgver"

    install -Dm755 build_bluecliff.py "$pkgdir/usr/bin/build_bluecliff.py"
    install -Dm755 blue-cliff-yad "$pkgdir/usr/bin/blue-cliff"
    install -Dm755 blue-cliff-zenity "$pkgdir/usr/bin/blue-cliff-zenity"

    sed 's|Exec=.*|Exec=/usr/bin/blue-cliff|' \
        blue-cliff-yad.desktop > blue-cliff.desktop.pkg
    install -Dm644 blue-cliff.desktop.pkg "$pkgdir/usr/share/applications/blue-cliff.desktop"
}

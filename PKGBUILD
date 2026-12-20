# Maintainer: bodhi.zazen <bodhi.zazen@proton.me>
pkgname=fortune-mod-blue-cliff
pkgver=1.0.4
pkgrel=1
pkgdesc="The Blue Cliff Record (Hekiganroku / Biyan Lu) kōans and commentary reader for fortune-mod"
arch=('any')
url="https://gitlab.com/bodhi.zazen/blue-cliff-record"
license=('GPL-3.0-or-later')
depends=('fortune-mod' 'gawk' 'python' 'tk' 'poppler')
optdepends=(
    'zenity: alternative plain-text dialog frontend'
    'noto-fonts-cjk: CJK brush-serif rendering for 碧巌録 header'
)
source=("$pkgname-$pkgver.tar.gz::$url/-/archive/v$pkgver/blue-cliff-record-v$pkgver.tar.gz")
sha256sums=('c49c148408a8f4ec8eefd55074a8fb3faa9479b9e24f00c627c37855958d59fd')

package() {
    cd "$srcdir/blue-cliff-record-v$pkgver"

    install -Dm755 build_bluecliff.py "$pkgdir/usr/bin/build_bluecliff.py"
    install -Dm755 blue-cliff-minimal "$pkgdir/usr/bin/blue-cliff"
    install -Dm755 blue-cliff-minimal "$pkgdir/usr/bin/blue-cliff-minimal"
    install -Dm755 blue-cliff-yad "$pkgdir/usr/bin/blue-cliff-full"

    sed 's|^Exec=.*|Exec=/usr/bin/blue-cliff-minimal --gui|'         blue-cliff-minimal.desktop > blue-cliff-minimal.desktop.pkg
    sed 's|^Exec=.*|Exec=/usr/bin/blue-cliff-full --gui|'         blue-cliff-full.desktop > blue-cliff-full.desktop.pkg

    install -Dm644 blue-cliff-minimal.desktop.pkg "$pkgdir/usr/share/applications/blue-cliff-minimal.desktop"
    install -Dm644 blue-cliff-full.desktop.pkg "$pkgdir/usr/share/applications/blue-cliff-full.desktop"
}

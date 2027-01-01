pkgname=redemption-bin
pkgver=1.3
pkgrel=2
pkgdesc="Recursive Directory Music Player"
arch=('x86_64')
url="https://github.com/CT-66/Redemption"
license=('GPL-3.0-only')

depends=(
    qt6-base
    mpv
    taglib
)

provides=('redemption')
conflicts=('redemption' 'redemption-git')

source=(
    "Redemption::https://github.com/CT-66/Redemption/releases/download/v1.3/Redemption"
    "Redemption.desktop::https://raw.githubusercontent.com/CT-66/Redemption/refs/heads/master/Redemption.desktop"
    "redemption.svg::https://raw.githubusercontent.com/CT-66/Redemption/refs/heads/master/Redemption.svg"
)

sha256sums=('7ae03e49c081e5282dc6d0ee2fa8639ddd20f791e68beffcc7a14a041ece8c74'
            '9e285f03e539876b8866ef913077695d2f4a49acde61f1cadd254d776a68c1f4'
            '5b41f3af1bf42ae234c469e7369d05a6fceb2c6889572ebe1a3f9a3aff422605')

package() {
    install -Dm755 "$srcdir/Redemption" "$pkgdir/usr/bin/Redemption"
    install -Dm644 "$srcdir/Redemption.desktop" "$pkgdir/usr/share/applications/Redemption.desktop"
    install -Dm644 "$srcdir/redemption.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/Redemption.svg"
}

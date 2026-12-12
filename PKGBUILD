# Maintainer: SharpIce <VupRbl@163.com>

# shellcheck disable=SC2148 disable=SC2034 disable=SC2154

# TODO: Upstream license is unknown

pkgname=bug-clicker-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Customizable desktop pet clicker"
arch=('any')
url="https://bugndev.web.app/#clk"
license=('unknown')
depends=('electron44')
optdepends=('xorg-xwayland: required for running under Wayland sessions')
makedepends=('asar')
source=("bug-clicker-${pkgver}.asar::https://github.com/BUG-INVADE/Bug-Clicker-download/releases/download/v${pkgver}/bug-clicker-${pkgver}.asar"
        "bug-clicker.sh"
        "bug-clicker.desktop")
noextract=("bug-clicker-${pkgver}.asar")
sha256sums=('d939e0a5b1e88b9478d574b04bcc34ec5d8b8f37b88fd97669e368983a5e4947'
            'b596a32feac2f57a5477695bd80fc5807aadd7038771c64df73d3e831656ffc6'
            'd2be2320d010908592fe869c88e86c2dd8666a3bbf86efa97dfc99894e7beedd')

prepare() {
    asar extract "$srcdir/bug-clicker-${pkgver}.asar" "$srcdir/app"

    # disable built-in auto-updater
    rm -f "$srcdir/app/src/update-config.json"

    asar pack "$srcdir/app" "$srcdir/app.asar"
}

package() {
    install -Dm644 "$srcdir/app.asar" "$pkgdir/usr/share/bug-clicker/app.asar"
    install -Dm755 "$srcdir/bug-clicker.sh" "$pkgdir/usr/bin/bug-clicker"
    install -Dm644 "$srcdir/bug-clicker.desktop" "$pkgdir/usr/share/applications/bug-clicker.desktop"
    install -Dm644 "$srcdir/app/assets/app-icon.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/bug_clicker.png"

    # install -Dm644 "$srcdir/app/assets/fonts/Pretendard-LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/Pretendard-LICENSE.txt"
}

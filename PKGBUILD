pkgname=alex4-bin
pkgver=1.4.1
pkgrel=1
pkgdesc='Definitive edition of Alex 4, a Retro platform game originally created by Johan Peitz'
arch=('x86_64' 'i686' 'aarch64' 'armv7l')
url="https://gitlab.com/alex4-revive/alex4"
license=('GPL2')
depends=('sdl2' 'zenity')
makedepends=('unzip')
sha256sums_x86_64=('843676914cbd2cc8c97decd5436fca5b2144717bc438c31a747b53d7f85b7aa6')
sha256sums_i686=('1c81b600d12bfb2b2eb7dc3f55feef6a0e9f2042f519085d239694540d7617ae')
sha256sums_aarch64=('cfc6d40abe19fb3cf090ba685b4ddbf11a376e8752252bbebb96b129c8723bbf')
sha256sums_armv7l=('5bdf5183a50979e24ade78aa7087e91cfefcfd79a43d8ab8cb97f8a913f0f625')
                   
source_x86_64=("https://gitlab.com/alex4-revive/binaries/$pkgver/-/blob/main/alex4-linux-x86_64.tar.xz")
source_i686=("https://gitlab.com/alex4-revive/binaries/$pkgver/-/blob/main/alex4-linux-i686.tar.xz")
source_aarch64=("https://gitlab.com/alex4-revive/binaries/$pkgver/-/blob/main/alex4-linux-aarch64.tar.xz")
source_armv7l=("https://gitlab.com/alex4-revive/binaries/$pkgver/-/blob/main/alex4-linux-armv7l.tar.xz")

package() {
    install -dm755 "$pkgdir/usr/bin"
    install -dm755 "$pkgdir/usr/share/icons"
    install -dm755 "$pkgdir/usr/local/share/alex4"
    install -dm755 "$pkgdir/usr/share/applications"

    find "$srcdir" -mindepth 1 -maxdepth 1 \
        ! -name '*.xz' \
        ! -name '*.desktop' \
        ! -name 'alex4.png' \
        -exec cp -a -t "$pkgdir/usr/local/share/alex4" -- {} +

    # Link to binary
    ln -s ../local/share/alex4/alex4 "$pkgdir/usr/bin/alex4"

    # Desktop Entry
    install -Dm644 "$srcdir/alex4.desktop" \
        "$pkgdir/usr/share/applications/alex4.desktop"
    install -Dm644 "$srcdir/alex4.png" \
        "$pkgdir/usr/share/icons/alex4.png"
}

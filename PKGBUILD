pkgname=alex4-bin
pkgver=1.4
pkgrel=1
pkgdesc='Definitive edition of Alex 4, a Retro platform game originally created by Johan Peitz'
arch=('x86_64' 'i686' 'aarch64' 'armv7l')
url="https://gitlab.com/alex4-revive/alex4"
license=('GPL2')
depends=('sdl2' 'zenity')
makedepends=('unzip')
sha256sums_x86_64=('6c8a03f94e7bc97439316fc39966deaae311443489cd5ab1ad37c6093aa87c9b')
sha256sums_i686=('b8f9e0eca16d56292164a81d61dc5a28b2eb6e8c08e9fa066c9cc2a59cafa4b3')
sha256sums_aarch64=('091e93ccace3ae8c25b28c431db361b20208596bf1a7ac3a3664902be6a48248')
sha256sums_armv7l=('eb4270dd04d2e3106c6a3a41732308c5928d8fdbcfb74af6ba96e3ae20e313bf')
                   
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

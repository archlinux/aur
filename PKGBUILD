# Maintainer: MegalithOfficial
pkgname=trilith-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Widgets for the desktop that run in a WebAssembly sandbox'
arch=('x86_64')
url='https://github.com/MegalithOfficial/trilith'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('rustup: build your own widgets'
            'xorg-xwayland: show widgets on GNOME')
provides=('trilith')
conflicts=('trilith')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/trilith-$pkgver-linux-x86_64.tar.gz")
sha256sums=('a769fc700b76c6cac00a8d574a0eb0f9cfbee89837239b285c6b4bc2793a1b85')

package() {
    cd "trilith-$pkgver-linux-x86_64"
    install -Dm755 bin/trilith -t "$pkgdir/usr/bin"
    cp -r --no-preserve=ownership share "$pkgdir/usr/"
    mv "$pkgdir/usr/share/licenses/trilith" "$pkgdir/usr/share/licenses/$pkgname"
}

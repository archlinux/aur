# Maintainer: MegalithOfficial
pkgname=trilith-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Widgets for the desktop that run in a WebAssembly sandbox'
arch=('x86_64' 'aarch64')
url='https://github.com/MegalithOfficial/trilith'
license=('GPL-3.0-only' 'MIT' 'OFL-1.1')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('rustup: build your own widgets'
            'xorg-xwayland: show widgets on GNOME')
provides=('trilith')
conflicts=('trilith')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/trilith-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/trilith-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('c2cc867d6a4a41c46aec6b9b100e48535a89547c74eb9dacf0c913d0c1363f7f')
sha256sums_aarch64=('aa3df96d0d7e421ab0052c4865603a1ea326eac437f20493265f2386fa229ca8')

package() {
    cd "trilith-$pkgver-linux-$CARCH"
    install -Dm755 bin/trilith -t "$pkgdir/usr/bin"
    cp -r --no-preserve=ownership share "$pkgdir/usr/"
    mv "$pkgdir/usr/share/licenses/trilith" "$pkgdir/usr/share/licenses/$pkgname"
}

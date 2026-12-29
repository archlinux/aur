# Maintainer: MegalithOfficial
pkgname=trilith-bin
pkgver=0.2.0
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
sha256sums_x86_64=('be22c7cf42aeebc97c8736581d94a087b07102ad822f6f7b50fb2b581489ef6a')
sha256sums_aarch64=('e96ccf4e2e2289655d87209839d2bb3efa0d46927fe45fc1a5a8ad05b5d855e9')

package() {
    cd "trilith-$pkgver-linux-$CARCH"
    install -Dm755 bin/trilith -t "$pkgdir/usr/bin"
    cp -r --no-preserve=ownership share "$pkgdir/usr/"
    mv "$pkgdir/usr/share/licenses/trilith" "$pkgdir/usr/share/licenses/$pkgname"
}

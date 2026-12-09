# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>
pkgname=protide-bin
_pkgname=protide
pkgver=0.1.0rc1
_tag="v${pkgver/rc/-rc.}"
pkgrel=1
pkgdesc="Native desktop API testing tool - HTTP, GraphQL, WebSocket, gRPC, tRPC, Socket.IO"
arch=('x86_64')
url="https://dreygur.js.org/protide/"
license=('MIT')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'openssl' 'vulkan-icd-loader')
optdepends=('wayland: Wayland sessions')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug')
source=("https://github.com/dreygur/protide/releases/download/$_tag/$_pkgname-$_tag-x86_64-linux.tar.gz"
        "https://raw.githubusercontent.com/dreygur/protide/$_tag/LICENSE")
sha256sums=('3c673100ff215fc5d00fef9bf45385fafb038aceb71776c28baf61565024be80'
            '8faf91fdd995c34f7a33b955b28c02075d203b7c6686a79a704d68b1c52a799f')

package() {
    cd "$_pkgname-$_tag-x86_64-linux"
    install -Dm755 protide "$pkgdir/usr/bin/protide"
    install -Dm644 protide.desktop "$pkgdir/usr/share/applications/protide.desktop"
    # 600x600, not a standard hicolor size
    install -Dm644 assets/protide-logo.png "$pkgdir/usr/share/pixmaps/protide.png"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

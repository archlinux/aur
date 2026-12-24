# Maintainer: clague <93119153+clague@users.noreply.github.com>
# Source tarball is fetched from the matching GitHub release tag (CI keeps pkgver, pkgrel and sha256 in sync).
pkgname=hyprland-plugin-window-ignore-alpha
pkgver=1.0.0
pkgrel=2
pkgdesc='Hyprland plugin adding a window-level ignore_alpha rule for blur'
arch=('x86_64')
url='https://github.com/clague/hyprland-window-ignore-alpha'
license=('MIT')
depends=('hyprland')
makedepends=('git' 'pkgconf')
install="$pkgname.install"
provides=('hyprland-window-ignore-alpha')
conflicts=('hyprland-window-ignore-alpha')
source=("$pkgname-$pkgver.tar.gz::https://github.com/clague/hyprland-window-ignore-alpha/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('18b4dfbe5d2855a5b4954056fc4b85e38ed33054c04e5792aac88150ca1635f5')

build() {
    cd "hyprland-window-ignore-alpha-$pkgver"
    g++ -std=c++23 -O2 -shared -fPIC main.cpp -o window-ignore-alpha.so $(pkg-config --cflags --libs hyprland)
}

package() {
    cd "hyprland-window-ignore-alpha-$pkgver"
    install -Dm755 window-ignore-alpha.so "$pkgdir/usr/lib/hyprland/plugins/window-ignore-alpha.so"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

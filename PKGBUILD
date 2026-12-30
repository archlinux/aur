# Maintainer: Student Wei <studentweis@gmail.com>
pkgname=ropy-prerelease-bin
pkgver=0.9.0alpha.1
pkgrel=1
pkgdesc='A clipboard manager built with Rust and GPUI (prerelease channel)'
arch=('x86_64')
url='https://github.com/weihyo/ropy'
license=('MIT')
depends=('glibc' 'gcc-libs' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'libglvnd' 'wayland')
optdepends=('xdg-desktop-portal: desktop-approved global shortcuts (requires a compatible backend)')
provides=("ropy=$pkgver")
conflicts=('ropy')
options=('!strip' '!debug')
source=("ropy-$pkgver.svg::$url/raw/refs/tags/v0.9.0-alpha.1/assets/logo.svg"
        'ropy.desktop')
source_x86_64=("ropy-$pkgver-x86_64.tar.xz::$url/releases/download/v0.9.0-alpha.1/ropy-x86_64-unknown-linux-gnu.tar.xz")
sha256sums=('755f4243b270ccc1447984c4f24b8e8d675c7dcb068df47b6e4aefbac84eefa0'
            '4246519d23a0b2b6399674d56690ed6b703f5f03671b31463441ebe63caa27ec')
sha256sums_x86_64=('dde129a1bbdbb107c539f2ab723f9360bc01c1cd3a79efd0eddb6c9c3dff4702')

package() {
    local release_dir="$srcdir/ropy-$CARCH-unknown-linux-gnu"
    install -Dm755 "$release_dir/ropy" "$pkgdir/usr/bin/ropy"
    install -Dm644 "$release_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/ropy.desktop" "$pkgdir/usr/share/applications/ropy.desktop"
    install -Dm644 "$srcdir/ropy-$pkgver.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/ropy.svg"
}

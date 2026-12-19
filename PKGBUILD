# Maintainer: Student Wei <studentweis@gmail.com>
pkgname=ropy-prerelease-bin
pkgver=0.8.0rc.1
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
source=("ropy-$pkgver.svg::$url/raw/refs/tags/0.8.0-rc.1/assets/logo.svg"
        'ropy.desktop')
source_x86_64=("ropy-$pkgver-x86_64.tar.xz::$url/releases/download/0.8.0-rc.1/ropy-x86_64-unknown-linux-gnu.tar.xz")
sha256sums=('974e82651f4a1b4ca75025b37bea5b3980daa8049a05545f42707dd432797e3d'
            '4246519d23a0b2b6399674d56690ed6b703f5f03671b31463441ebe63caa27ec')
sha256sums_x86_64=('06b8e53b6213534d88906044373d6794114fa68a12a645d6e32ae8b92f720ecf')

package() {
    local release_dir="$srcdir/ropy-$CARCH-unknown-linux-gnu"
    install -Dm755 "$release_dir/ropy" "$pkgdir/usr/bin/ropy"
    install -Dm644 "$release_dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 "$srcdir/ropy.desktop" "$pkgdir/usr/share/applications/ropy.desktop"
    install -Dm644 "$srcdir/ropy-$pkgver.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/ropy.svg"
}

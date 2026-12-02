# Maintainer: guitaripod <marcus@midgarcorp.cc>
pkgname=glint-shot
pkgver=0.2.2
pkgrel=1
pkgdesc='Fast screenshots for KDE Plasma Wayland, straight through KWin ScreenShot2'
arch=('x86_64')
url='https://github.com/guitaripod/glint'
license=('GPL-3.0-or-later')
depends=('gtk4' 'wl-clipboard' 'libnotify')
makedepends=('cargo')
source=("$pkgname-$pkgver.tar.gz::https://github.com/guitaripod/glint/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('75e1c30aeb21c04849c9b4e7a6b04d472ca6621df42135e3b4ceb8d703b35731')

prepare() {
    cd "glint-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "glint-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo build --frozen --release
}

package() {
    cd "glint-$pkgver"
    install -Dm755 target/release/glint "$pkgdir/usr/bin/glint"
    install -Dm644 packaging/glint.desktop "$pkgdir/usr/share/applications/glint.desktop"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

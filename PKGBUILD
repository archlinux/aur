pkgname=giligili
pkgver=0.1.10
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://github.com/mengdehong/GiliGili'
license=('MIT')
depends=(gcc-libs glib2 glibc libglvnd libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
makedepends=(fontconfig git rust)
options=(!debug !lto !strip)
source=("$pkgname::git+$url.git#commit=6cb5e857829d2975f794462fc705d01ec1bfdabe")
sha256sums=(SKIP)
_cargo_profile=dist

prepare() {
    cd "$srcdir/$pkgname"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
    cd "$srcdir/$pkgname"
    cargo build --frozen --profile "$_cargo_profile" --package giligili --bin giligili
}

package() {
    cd "$srcdir/$pkgname"
    install -Dm755 "${CARGO_TARGET_DIR:-target}/$_cargo_profile/giligili" "$pkgdir/usr/bin/giligili"
    install -Dm644 scripts/linux/giligili.desktop "$pkgdir/usr/share/applications/giligili.desktop"
    install -Dm644 logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/giligili.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 crates/app-ui/assets/iconoir/LICENSE "$pkgdir/usr/share/licenses/$pkgname/iconoir"
}

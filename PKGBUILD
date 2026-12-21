pkgname=giligili
pkgver=0.1.23
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://giligili.wenmou.top/'
license=('MIT')
depends=(fontconfig glib-networking glib2 glibc libcrypto.so libgcc libglvnd 'libmpv.so=2-64' libssl.so libxcb libxkbcommon libxkbcommon-x11 mesa mpv openssl wayland)
makedepends=(git rust)
options=(!debug !lto !strip)
source=("$pkgname::git+https://github.com/mengdehong/GiliGili.git#commit=f5f0b4ff7245b4c0d22f9a2bcaf5d2b05e0416e6")
sha256sums=(SKIP)
_cargo_profile=dist

prepare() {
    cd "$srcdir/$pkgname"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
    cd "$srcdir/$pkgname"
    GILIGILI_RIFE_PUBLIC_KEY=WkMAz52gWlMdgHCvyc/sqvuCDNm3hqa3hsPFhVJUIXk= cargo build --frozen --profile "$_cargo_profile" --package giligili --bin giligili
}

package() {
    cd "$srcdir/$pkgname"
    install -Dm755 "${CARGO_TARGET_DIR:-target}/$_cargo_profile/giligili" "$pkgdir/usr/bin/giligili"
    install -Dm644 scripts/linux/giligili.desktop "$pkgdir/usr/share/applications/giligili.desktop"
    install -Dm644 logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/giligili.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 crates/ui-kit/assets/iconoir/LICENSE "$pkgdir/usr/share/licenses/$pkgname/iconoir"
}

pkgname=giligili
pkgver=0.2.0
pkgrel=1
pkgdesc='A native Bilibili desktop client'
arch=(x86_64)
url='https://giligili.wenmou.top/'
license=('MIT')
depends=(alsa-lib fontconfig freetype2 fribidi glib-networking glib2 glibc gnutls harfbuzz lcms2 libcrypto.so libgcc libglvnd libpulse libssl.so libstdc++ libva libvdpau libx11 libxcb libxext libxkbcommon libxkbcommon-x11 libxpresent libxrandr libxss mesa openssl vulkan-icd-loader wayland zimg zlib)
makedepends=(cmake git hwdata nasm ninja patchelf python rust)
options=(!debug !lto !strip)
source=("$pkgname::git+https://github.com/mengdehong/GiliGili.git#commit=2156523b0dd9a04981b74aa11a7b6e99d8414065")
sha256sums=(SKIP)
_cargo_profile=dist

prepare() {
    cd "$srcdir/$pkgname"
    cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
    cd "$srcdir/$pkgname"
    rm -rf "$srcdir/mpv"
    cargo run --frozen -p xtask -- build-libmpv "$srcdir/mpv"
    export MPV_DIR="$srcdir/mpv/build"
    cargo build --frozen --profile "$_cargo_profile" --package giligili --bin giligili
}

package() {
    cd "$srcdir/$pkgname"
    install -Dm755 "${CARGO_TARGET_DIR:-target}/$_cargo_profile/giligili" "$pkgdir/usr/bin/giligili"
    ln -s giligili "$pkgdir/usr/bin/gili"
    install -Dm755 "$srcdir/mpv/build/libmpv.so.2" "$pkgdir/usr/lib/giligili/libmpv.so.2"
    install -Dm644 "$srcdir/mpv/build/glslang.LICENSE" "$pkgdir/usr/share/licenses/$pkgname/glslang"
    install -Dm644 "$srcdir/mpv/build/libass.LICENSE" "$pkgdir/usr/share/licenses/$pkgname/libass"
    install -Dm644 scripts/desktop/linux/giligili.desktop "$pkgdir/usr/share/applications/giligili.desktop"
    install -Dm644 assets/brand/logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/giligili.svg"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 assets/icons/iconoir/LICENSE "$pkgdir/usr/share/licenses/$pkgname/iconoir"
}

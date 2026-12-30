# Maintainer: AkusenArcade <akudesyn@gmail.com>

pkgname=stroma
_tag=v0.1.0-beta.33
pkgver=0.1.0beta33
pkgrel=1
# The Genoma tag Stroma is built against: its renderer is compiled in, from
# the checkout beside Stroma's (Cargo.toml's `../Genoma` paths).
_genoma=v0.1.64
pkgdesc="A Wayland compositor for gaming, streaming and content creation, the Bioma suite's (beta)"
arch=('x86_64' 'aarch64')
url="https://github.com/AkusenArcade/Stroma"
license=('GPL-3.0-or-later')
depends=(
    'gcc-libs'
    'glibc'
    'wayland'
    'libxkbcommon'
    'libinput'
    'libdrm'
    # GBM buffers for the screens.
    'mesa'
    # The seat: seatd, or logind through libseat.
    'seatd'
    'systemd-libs'
    # Screen casts (the portal backend).
    'libpipewire'
    # Pictures in HEIF and AVIF: genoma-picture, compiled in.
    'libheif'
    'lua'
    # Everything is drawn through Genoma's renderer, on Vulkan alone.
    'vulkan-icd-loader'
    'vulkan-driver'
    # X11 programs: Xwayland, started at the first one.
    'xorg-xwayland'
)
optdepends=(
    'xdg-desktop-portal: screen casts, remote desktop and global shortcuts for programs'
    'xdg-desktop-portal-gtk: the other portals (file chooser, settings)'
    'xdg-terminal-exec: the terminal on Mod+T'
    'bioma-shell: the Bioma shell, which gives the windows its look'
)
makedepends=('cargo' 'clang' 'git')
# libspa builds a small C shim that makepkg's LTO turns into bitcode, which
# Rust's linker cannot resolve (undefined spa_format_parse_libspa_rs).
# The function names stay in (package() takes out the rest): a crash report
# without them says nothing.
options=('!lto' '!strip')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz"
        "genoma-${_genoma#v}.tar.gz::https://github.com/AkusenArcade/Genoma/archive/refs/tags/$_genoma.tar.gz")
sha256sums=('144253c846d35ed10bf22aa8f56826bfbfdc25f004c42f2b3ebe8680dbd3060a'
            'c515f623f1a39e27edbb316b6d8aeaacabd3e048382fa9eb2ecd149ad0279b4b')

prepare() {
    # Stroma/ and Genoma/ side by side, as the paths in Cargo.toml expect.
    rm -rf "$srcdir/Stroma" "$srcdir/Genoma"
    mv "$srcdir/Stroma-${_tag#v}" "$srcdir/Stroma"
    mv "$srcdir/Genoma-${_genoma#v}" "$srcdir/Genoma"
    cd "$srcdir/Stroma"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$srcdir/Stroma"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release --package stroma --bin stroma
}

package() {
    cd "$srcdir/Stroma"
    install -Dm755 target/release/stroma "$pkgdir/usr/bin/stroma"
    strip --strip-debug "$pkgdir/usr/bin/stroma"
    install -Dm755 scripts/stroma-session "$pkgdir/usr/bin/stroma-session"
    install -Dm644 dist/stroma.desktop "$pkgdir/usr/share/wayland-sessions/stroma.desktop"
    install -Dm644 dist/stroma.portal "$pkgdir/usr/share/xdg-desktop-portal/portals/stroma.portal"
    install -Dm644 dist/stroma-portals.conf "$pkgdir/usr/share/xdg-desktop-portal/stroma-portals.conf"
    install -Dm644 dist/stroma-session.target "$pkgdir/usr/lib/systemd/user/stroma-session.target"
    install -Dm644 protocol/stroma-scene-v1.xml "$pkgdir/usr/share/stroma/protocol/stroma-scene-v1.xml"
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
    install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

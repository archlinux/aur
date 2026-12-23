# Maintainer: Wabuo <6383080+Wabuo@users.noreply.github.com>
# Contributor: Samuel Bachmann <samuel.bachmann@gmail.com> (upstream developer)
pkgname=dropshade
pkgver=0.17.0 # x-release-please-version
pkgrel=1
pkgdesc="A modern drop-down terminal, written in Rust and built on iced and alacritty_terminal. Uses layer-shell where available — ships a GNOME Shell extension. Global hotkey, tray icon, GPU (wgpu) or CPU (tiny-skia) rendering."
arch=('x86_64' 'aarch64')
url="https://github.com/samuelba/dropshade"
license=('MIT' 'GPL-2.0-or-later')
depends=('glibc' 'libgcc' 'libxkbcommon' 'wayland' 'hicolor-icon-theme')
makedepends=('cargo')
checkdepends=('ttf-dejavu')
optdepends=(
    'vulkan-icd-loader: GPU rendering instead of the CPU fallback'
    'gnome-shell: drop down on GNOME through the bundled Shell extension'
    'xdg-desktop-portal: global hotkey on KDE Plasma'
    'libxcursor: X11 sessions'
    'libxi: X11 sessions'
    'libxrandr: X11 sessions'
)
options=('!debug' '!lto')
# Upstream source tarball + PGP signature, verified natively by makepkg
# against validpgpkeys. Import the key once:
#   gpg --keyserver keyserver.ubuntu.com --recv-keys D8EEAF75CF91C1CE7DCD8375D437AC798AE737C2
# (or import packaging/repo/dropshade.asc from the upstream source tree).
validpgpkeys=('D8EEAF75CF91C1CE7DCD8375D437AC798AE737C2')
source=("$pkgname-$pkgver.tar.gz::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz"
        "$pkgname-$pkgver.tar.gz.sig::$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.gz.sig")
sha256sums=('5f2a9c98c6980d1291cbabb208145df7fe71bae0f0bb196db934ad4180efdc04'
            'SKIP')

prepare() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p dropshade
}

check() {
    cd "$pkgname-$pkgver"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen --workspace
}

package() {
    cd "$pkgname-$pkgver"
    local app_id=dev.samuelba.Dropshade
    local extension="$pkgdir/usr/share/gnome-shell/extensions/dropshade@samuelba.dev"

    install -Dm755 target/release/dropshade -t "$pkgdir/usr/bin/"
    install -Dm644 "packaging/$app_id.desktop" -t "$pkgdir/usr/share/applications/"
    install -Dm644 "packaging/$app_id.metainfo.xml" -t "$pkgdir/usr/share/metainfo/"
    install -Dm644 packaging/icons/hicolor/scalable/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"
    install -Dm644 packaging/icons/hicolor/symbolic/apps/*.svg -t "$pkgdir/usr/share/icons/hicolor/symbolic/apps/"

    install -Dm644 gnome-extension/*.js gnome-extension/metadata.json gnome-extension/LICENSE -t "$extension/"
    install -Dm644 gnome-extension/icons/*.svg -t "$extension/icons/"
    install -Dm644 gnome-extension/schemas/*.gschema.xml -t "$pkgdir/usr/share/glib-2.0/schemas/"

    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 gnome-extension/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-gnome-extension"
}

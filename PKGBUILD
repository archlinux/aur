# Maintainer: Martin Stark <m@ayu.im>
pkgname=nvoc-gui
pkgver=0.1.0
pkgrel=1
pkgdesc="Desktop GUI for nvoc, an overclocking utility for NVIDIA GPUs"
arch=('x86_64')
url="https://github.com/martinstark/nvoc-gui"
license=('MIT')
# vulkan-icd-loader and wayland are loaded at run time, so the binary does not list them. GPUI does
# not start without one of the few fonts it knows. ttf-font is not enough, as it may be another one.
depends=('adwaita-fonts' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'nvoc-cli>=0.5.0' 'polkit' 'vulkan-icd-loader' 'wayland')
optdepends=('nvidia-utils: required for GPU communication via NVML'
            'mate-polkit: password prompt for compositors without a polkit agent, such as Sway'
            'xdg-desktop-portal: follow the light or dark style of the desktop')
# Needs Rust 1.100 or later. rustup takes the version in rust-toolchain.toml and downloads it if it
# is missing. The rust package ignores that file, and cargo stops if it is too old.
makedepends=('cargo' 'fontconfig' 'freetype2' 'jq')
# GCC's LTO objects cannot be read by the linker that rustup's Rust brings along.
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz")
sha256sums=('bb45c79e557d8b9d6cff4a736c1f0a64cda515bfdba5135152e498c3b71c8c9a')

prepare() {
    cd "$pkgname-$pkgver"
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release
    packaging/licenses.sh >THIRD-PARTY
}

check() {
    cd "$pkgname-$pkgver"
    export CARGO_TARGET_DIR=target
    # The same profile as in build(), so the dependencies are not built twice.
    cargo test --frozen --release
}

package() {
    cd "$pkgname-$pkgver"
    install -Dm755 -t "$pkgdir/usr/bin/" target/release/nvoc-gui
    install -Dm644 -t "$pkgdir/usr/share/applications/" packaging/nvoc-gui.desktop
    install -Dm644 -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/" packaging/nvoc-gui.svg
    install -Dm644 -t "$pkgdir/usr/share/polkit-1/actions/" packaging/nvoc-gui.policy
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE THIRD-PARTY
    install -Dm644 assets/icons/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-icons"
    install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname/" README.md
}

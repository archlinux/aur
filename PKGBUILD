# Maintainer: Kaii <https://github.com/crweul>
#
# The release workflow of https://github.com/crweul/make-your-choice publishes this file to the
# AUR. It sets pkgver and adds to depends every library the binary links or loads at runtime.
pkgname=make-your-choice
pkgver=3.2.2
pkgrel=1
pkgdesc="Pick the Dead by Daylight server regions you want to play on"
arch=('x86_64')
url="https://github.com/crweul/make-your-choice"
license=('GPL-3.0-or-later')
depends=('dbus' 'fontconfig' 'freetype2' 'glibc' 'libgcc' 'libglvnd' 'libstdc++' 'libx11' 'libxcb' 'libxcursor' 'libxi' 'libxkbcommon' 'libxkbcommon-x11' 'libxrender' 'polkit' 'wayland')
makedepends=('cargo' 'git')
optdepends=('nftables: Enforced mode, which adds firewall rules so the game can’t fall back to a region you didn’t pick')
options=('!lto')
install=make-your-choice.install
source=("git+https://github.com/crweul/make-your-choice.git#tag=v$pkgver")
sha256sums=('SKIP')

prepare() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo build --frozen --release -p myc-app
}

check() {
    cd "$pkgname"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    cargo test --frozen -p myc-core
}

package() {
    cd "$pkgname"
    install -Dm755 target/release/make-your-choice -t "$pkgdir/usr/bin"
    install -Dm644 packaging/linux/io.github.crweul.MakeYourChoice.desktop -t "$pkgdir/usr/share/applications"
    install -Dm644 assets/logo.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/make-your-choice.png"
    install -Dm644 packaging/linux/io.github.crweul.makeyourchoice.policy -t "$pkgdir/usr/share/polkit-1/actions"
}

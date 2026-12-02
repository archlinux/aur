# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=savesync-desktop
pkgver=0.1.0
pkgrel=1
pkgdesc="Cloud saves for Steam, Switch emulators, recomps and repacks, with a history on your own SaveSync server"
arch=('x86_64')
url="https://github.com/savesync-app/savesync-desktop"
license=('MIT')
# The window is drawn with Rune, which opens fontconfig, the Vulkan loader,
# wayland and libxkbcommon by name. vulkan-driver: the loader alone draws nothing.
depends=('gcc-libs' 'glibc' 'fontconfig' 'hicolor-icon-theme' 'libxkbcommon' 'vulkan-driver'
         'vulkan-icd-loader' 'wayland')
makedepends=('cargo')
# The app installs its Decky plugin with pkexec, which asks for the password.
optdepends=('polkit: install the SaveSync plugin for Decky Loader from the app')
# !debug: upstream's release profile strips the binary itself. !lto: makepkg's
# LTO flags break the link of the C code in ring and zstd.
options=('!debug' '!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('a13a0591baa168b5d1c01cab7ccc5308042b0f785e7c0fe872b378f688d5e149')

prepare() {
  cd "${pkgname}-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}

build() {
  cd "${pkgname}-${pkgver}"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --release --frozen
}

package() {
  cd "${pkgname}-${pkgver}"

  install -Dm755 target/release/savesync-desktop "$pkgdir/usr/bin/savesync-desktop"
  install -Dm644 linux/app.savesync.SaveSync.desktop "$pkgdir/usr/share/applications/app.savesync.SaveSync.desktop"
  install -Dm644 res/logo.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/app.savesync.SaveSync.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# Maintainer: Eugene Flanagin <eflanagin@pm.me>
#
# kitbash is Copyright (C) 2026 by Eugene Flanagin. Licensed under the MIT License.
# It never downloads or bundles NVIDIA files; the projects it works with are under their own licences
# (see CREDITS.md in the package's doc folder).

pkgname=kitbash
pkgver=0.3.0
pkgrel=1
pkgdesc="Linux/Proton manager for game upscaler packs: OptiScaler, DLSS-NR (DLSSNR-AMD), RR (OtterRR/OpenRR) and FSR 4, with per-game install, sync and exact uninstall"
arch=('x86_64')
url="https://github.com/eugenesflanagin-spec/kitbash"
license=('MIT')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libarchive' 'libgcc' 'libsoup3' 'webkit2gtk-4.1')  # libarchive: bsdtar for nr assemble
makedepends=('cargo')
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('f3b44ad0c292b0f4462a15cfe39d8a70c59e71938f0921be6cf7ac5a4e629304')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release --workspace
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 target/release/kitbash target/release/kitbash-gui -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md CHANGELOG.md CREDITS.md SECURITY.md docs/kitbash-user-guide.pdf \
    -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 assets/kitbash-512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/kitbash.png"
  install -Dm644 src-tauri/icons/128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/kitbash.png"
  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/kitbash.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=kitbash
GenericName=Upscaler pack manager
Comment=Install OptiScaler, DLSS-NR, RR and FSR 4 packs into Linux/Proton games
Exec=kitbash-gui
Icon=kitbash
Terminal=false
Categories=Game;
Keywords=OptiScaler;FSR;DLSS;upscaler;Proton;
DESKTOP
}

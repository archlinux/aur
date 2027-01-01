# Maintainer: Kaydax <contact+aur@kaydax.xyz>

pkgname=rustudio-git
pkgver=0.11.5.r0.ga00f0eb
pkgrel=1
pkgdesc="A native Linux Roblox Studio, written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/rustudio-org/rustudio"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'alsa-lib' 'systemd-libs' 'hicolor-icon-theme'
         'vulkan-icd-loader' 'libxkbcommon' 'libglvnd' 'wayland')
makedepends=('git' 'cargo' 'gcc' 'pkg-config')
provides=('rustudio')
conflicts=('rustudio' 'rustudio-bin')
source=("rustudio::git+$url")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/rustudio"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/rustudio"
  export RUSTUP_TOOLCHAIN=stable
  cargo build --release --locked --bin rustudio
}

package() {
  cd "$srcdir/rustudio"

  install -Dm755 target/release/rustudio -t "$pkgdir/usr/bin"

  # api-dump.json and the bundled plugins are found beside the binary via
  # <exe>/../share/rustudio (src/paths.rs, src/plugin_host/source.rs).
  install -Dm644 api-dump.json "$pkgdir/usr/share/rustudio/api-dump.json"
  cp -R plugins "$pkgdir/usr/share/rustudio/plugins"

  install -Dm644 assets/linux/rustudio.desktop "$pkgdir/usr/share/applications/rustudio.desktop"
  local size
  for size in 16 24 32 48 64 128 256 512; do
    install -Dm644 "assets/icons/rustudio-$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/rustudio.png"
  done
  install -Dm644 assets/icons/rustudio.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/rustudio.svg"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
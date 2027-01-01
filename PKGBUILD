# Maintainer: Kaydax <contact+aur@kaydax.xyz>

pkgname=rustudio-bin
pkgver=0.11.5
pkgrel=1
pkgdesc="A native Linux Roblox Studio, written in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/rustudio-org/rustudio"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'alsa-lib' 'systemd-libs' 'hicolor-icon-theme'
         'vulkan-icd-loader' 'libxkbcommon' 'libglvnd' 'wayland')
provides=('rustudio')
conflicts=('rustudio' 'rustudio-git')
source=("https://github.com/rustudio-org/rustudio/releases/download/v$pkgver/rustudio-linux-$CARCH.tar.gz")
if [ "$CARCH" = "x86_64" ]; then
  sha256sums=('3a6e07743b75ba31f58cfb76eff4c68b7a817c0b13c65db3fa6c26383da8825e')
else
  sha256sums=('941633509c625a94d7d6e07f1a68222323f33d25522696d0cb17a10802d0e725')
fi

package() {
  cd "rustudio-linux-$CARCH"

  install -Dm755 rustudio "$pkgdir/usr/bin/rustudio"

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

  # Files copied out of the archive keep the build user's ownership.
  chown -R root:root "$pkgdir"
}
# Maintainer: Sho <sho@ixo.dev>
pkgname=ixo-bin
pkgver=1.8.10
pkgrel=1
pkgdesc="Ultra-lightweight, privacy-first, GPU-accelerated native Rust web browser"
arch=('x86_64')
url="https://github.com/ixo-project/ixo"
license=('MIT')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'atk'
  'gtk3'
  'libcups'
  'libdrm'
  'libxkbcommon'
  'mesa'
  'nspr'
  'nss'
  'vulkan-icd-loader'
)
optdepends=(
  'vulkan-intel: Vulkan Zero-Copy GPU acceleration on Intel GPUs'
  'vulkan-radeon: Vulkan Zero-Copy GPU acceleration on AMD GPUs'
  'nvidia-utils: Vulkan Zero-Copy GPU acceleration on NVIDIA GPUs'
  'xdg-desktop-portal: Wayland screen sharing and native file dialogs'
)
provides=('ixo')
conflicts=('ixo')
options=('!strip')
install=ixo-bin.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/ixo-project/ixo/releases/download/v1.8.10/ixo-1.8.10-linux-x86_64.tar.gz")
sha256sums=('e0144694be2e6ea885fa684eaa276dd8baf815d32c6819375e16897797d7ed16')

package() {
  local _src="$srcdir/ixo-1.8.10-linux-x86_64"
  install -dm755 "$pkgdir/opt/ixo" "$pkgdir/usr/bin"
  cp -a "$_src/." "$pkgdir/opt/ixo/"
  rm -f "$pkgdir/opt/ixo/install.sh" "$pkgdir/opt/ixo/uninstall.sh" \
        "$pkgdir/opt/ixo/ixo.desktop" "$pkgdir/opt/ixo/ixo.png"
  chmod 755 "$pkgdir/opt/ixo/ixo"
  if [[ -f "$pkgdir/opt/ixo/chrome-sandbox" ]]; then
    chmod 4755 "$pkgdir/opt/ixo/chrome-sandbox"
  fi
  ln -sf /opt/ixo/ixo "$pkgdir/usr/bin/ixo"
  install -Dm644 "$_src/ixo.png" "$pkgdir/usr/share/icons/hicolor/128x128/apps/ixo.png"
  install -Dm644 "$_src/ixo.png" "$pkgdir/usr/share/pixmaps/ixo.png"
  sed 's|^Icon=ixo$|Icon=/usr/share/icons/hicolor/128x128/apps/ixo.png|' \
    "$_src/ixo.desktop" > "$srcdir/ixo.desktop.patched"
  install -Dm644 "$srcdir/ixo.desktop.patched" "$pkgdir/usr/share/applications/ixo.desktop"
}

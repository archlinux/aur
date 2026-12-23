pkgname=wayland-mcp
pkgver=0.6.0
pkgrel=1
pkgdesc="MCP server that lets AI agents see and operate a Linux Wayland desktop"
arch=('x86_64')
url="https://github.com/alex-oleshkevich/wayland-mcp"
license=('MIT')
depends=('glibc' 'libgcc' 'libpipewire' 'libxkbcommon')
makedepends=('cargo' 'clang')
optdepends=(
  'xdg-desktop-portal: desktop capture and input on GNOME and KDE'
  'curl: download OCR models'
  'ffmpeg: screen recording'
  'dbus: private sandbox bus'
  'glib2: sandbox bus configuration'
  'at-spi2-core: accessibility in sandboxes'
  'sway: Sway sandbox'
  'labwc: labwc sandbox'
  'wlr-randr: labwc output sizing'
  'niri: niri sandbox and window control'
  'hyprland: Hyprland sandbox'
  'river-classic: river sandbox'
)
conflicts=('wayland-mcp-git' 'wayland-mcp-bin')
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('1f3af8c903a6798c2290fa6b4922a443e924ea82dac43810e3d01082288c6882')

prepare() {
  cd "wayland-mcp-${pkgver}"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "wayland-mcp-${pkgver}"
  cargo build --frozen --release --bin wayland-mcp
}

package() {
  cd "wayland-mcp-${pkgver}"
  install -Dm755 target/release/wayland-mcp "${pkgdir}/usr/bin/wayland-mcp"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

pkgname=wayland-mcp-bin
pkgver=0.6.0
pkgrel=1
pkgdesc="MCP server that lets AI agents see and operate a Linux Wayland desktop (binary release)"
arch=('x86_64')
url="https://github.com/alex-oleshkevich/wayland-mcp"
license=('MIT')
depends=('glibc' 'libgcc' 'libpipewire' 'libxkbcommon')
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
provides=("wayland-mcp=${pkgver}")
conflicts=('wayland-mcp-git' 'wayland-mcp')
source=("${url}/releases/download/v${pkgver}/wayland-mcp-v${pkgver}-linux-amd64.tar.gz")
sha256sums=('268cd19d7b7c48dd49b1d3cd3f10a9358c9301625314791b94a8923dbd00306f')

package() {
  cd "wayland-mcp-v${pkgver}-linux-amd64"
  install -Dm755 wayland-mcp "${pkgdir}/usr/bin/wayland-mcp"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

pkgname=wayland-mcp-git
pkgver=0.6.0.r0.g96131e6
pkgrel=1
pkgdesc="MCP server that lets AI agents see and operate a Linux Wayland desktop (git version)"
arch=('x86_64')
url="https://github.com/alex-oleshkevich/wayland-mcp"
license=('MIT')
depends=('glibc' 'libgcc' 'libpipewire' 'libxkbcommon')
makedepends=('git' 'cargo' 'clang')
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
conflicts=('wayland-mcp' 'wayland-mcp-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd wayland-mcp
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd "wayland-mcp"
  cargo fetch --locked --target x86_64-unknown-linux-gnu
}

build() {
  cd "wayland-mcp"
  cargo build --frozen --release --bin wayland-mcp
}

package() {
  cd "wayland-mcp"
  install -Dm755 target/release/wayland-mcp "${pkgdir}/usr/bin/wayland-mcp"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

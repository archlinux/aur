# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard-bin
pkgver=1.8.0
pkgrel=1
pkgdesc="Native desktop system monitor written in Rust (prebuilt)"
arch=('x86_64')
url="https://github.com/Alejopek/Sys-Dashboard-"
license=('ISC')
provides=("sys-dashboard=$pkgver")
conflicts=('sys-dashboard')
options=('!strip' '!debug')
depends=('glibc>=2.34' 'libgcc' 'hicolor-icon-theme' 'libglvnd' 'libx11' 'libxcb' 'libxkbcommon' 'wayland')
optdepends=(
  'iproute2: network interface listing via ip'
  'iputils: latency and jitter checks via ping'
  'pipewire-audio: interface sounds via pw-play'
  'libpulse: interface sounds via paplay'
  'vulkan-icd-loader: Vulkan rendering backend'
  'polkit: allow reading CPU and GPU power'
  'librsvg: SVG application icons'
  'xdg-utils: open links'
  'curl: update check'
)
source=("${url}/releases/download/v${pkgver}/sys-dashboard-${pkgver}-${CARCH}.tar.gz")
sha256sums=('d2906be964595e84cce2bc0e44d232d74c1d3b11abf429bd0839c40cd7a8d4ce')

package() {
  install -Dm755 usr/bin/sys-dashboard "$pkgdir/usr/bin/sys-dashboard"
  install -Dm644 usr/share/applications/sys-dashboard.desktop "$pkgdir/usr/share/applications/sys-dashboard.desktop"
  install -Dm644 usr/share/licenses/sys-dashboard/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cp -r usr/share/icons "$pkgdir/usr/share/"
}

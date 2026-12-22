# Maintainer: alejopek alejopek62@gmail.com
pkgname=sys-dashboard-bin
pkgver=1.3.0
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
)
source=("${url}/releases/download/v${pkgver}/sys-dashboard-${pkgver}-${CARCH}.tar.gz")
sha256sums=('8261b4b45a0f7b9790fd4a4460752d75d6dfc5ff343b7e545a834ed77983e02f')

package() {
  install -Dm755 usr/bin/sys-dashboard "$pkgdir/usr/bin/sys-dashboard"
  install -Dm644 usr/share/applications/sys-dashboard.desktop "$pkgdir/usr/share/applications/sys-dashboard.desktop"
  install -Dm644 usr/share/licenses/sys-dashboard/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cp -r usr/share/icons "$pkgdir/usr/share/"
}

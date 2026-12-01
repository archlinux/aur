# Contributor: Lēctia (Eden) Landau <lectia@wizard.enterprises>
# Maintainer: tee < teeaur at duck dot com >
pkgname=anywherelan-tray-bin
pkgver=0.21.0
pkgrel=1
pkgdesc="Peer-to-peer mesh VPN and socks5 proxy (tray/desktop version, prebuilt)"
arch=('x86_64' 'aarch64' 'armv7h' 'i686')
url="https://github.com/anywherelan/awl"
license=(MPL-2.0)
provides=('anywherelan-tray')
conflicts=('anywherelan-tray')
source_x86_64=("awl-tray-linux-amd64-v$pkgver.tar.gz::https://github.com/anywherelan/awl/releases/download/v$pkgver/awl-tray-linux-amd64-v$pkgver.tar.gz")
source_aarch64=("awl-tray-linux-arm64-v$pkgver.tar.gz::https://github.com/anywherelan/awl/releases/download/v$pkgver/awl-tray-linux-arm64-v$pkgver.tar.gz")
source_armv7h=("awl-tray-linux-arm-v$pkgver.tar.gz::https://github.com/anywherelan/awl/releases/download/v$pkgver/awl-tray-linux-arm-v$pkgver.tar.gz")
source_i686=("awl-tray-linux-386-v$pkgver.tar.gz::https://github.com/anywherelan/awl/releases/download/v$pkgver/awl-tray-linux-386-v$pkgver.tar.gz")
sha256sums_x86_64=('f973eace84e6e74ec11f67d19802e9b78b917f4c7ec7d210264efe0eb379cfc3')
sha256sums_aarch64=('fa68a55b98f485a9568a7faecd01fad9bfb86567f67402d910cf189ed0e49207')
sha256sums_armv7h=('f1a735ec28c8c1b18e69211999cf8d81308d16523326f25a37d6fe50b1897097')
sha256sums_i686=('92cbc680de48628d60d541798508114b6119a1a80782688758bfc51fd29cbb3b')

package() {
  install -Dm755 awl-tray "$pkgdir/usr/bin/awl-tray"
}

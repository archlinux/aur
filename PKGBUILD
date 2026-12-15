# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from Hy4 flash.

pkgname=tun2proxy-bin
pkgver=0.8.9
pkgrel=1
pkgdesc="Tunnel (TUN) interface for SOCKS and HTTP proxies — prebuilt binary"
arch=('x86_64' 'i686' 'aarch64' 'armv7h')
url='https://github.com/tun2proxy/tun2proxy'
license=('MIT')
depends=('glibc' 'gcc-libs')
provides=('tun2proxy')
conflicts=('tun2proxy')
options=('!strip' '!debug')

source_x86_64=("tun2proxy-x86_64.zip::https://github.com/tun2proxy/tun2proxy/releases/download/v${pkgver}/tun2proxy-x86_64-unknown-linux-gnu.zip")
source_aarch64=("tun2proxy-aarch64.zip::https://github.com/tun2proxy/tun2proxy/releases/download/v${pkgver}/tun2proxy-aarch64-unknown-linux-gnu.zip")
source_i686=("tun2proxy-i686.zip::https://github.com/tun2proxy/tun2proxy/releases/download/v${pkgver}/tun2proxy-i686-unknown-linux-musl.zip")
source_armv7h=("tun2proxy-armv7h.zip::https://github.com/tun2proxy/tun2proxy/releases/download/v${pkgver}/tun2proxy-armv7-unknown-linux-musleabihf.zip")
source=("LICENSE::https://raw.githubusercontent.com/tun2proxy/tun2proxy/master/LICENSE")
sha256sums_x86_64=('8154095facb22fa0fc9620d69966da52eff61a19049cd18cd3f3236e54631385')
sha256sums_aarch64=('d6773aa85fe79a57c7fd3877832b6bca2edbda02614d2a018819c48db4a20c1')
sha256sums_i686=('b8bad1191433a5ce033c786f24f8e0ec39ab825015d0b6bde1155385bedbee22')
sha256sums_armv7h=('2298986350158b094b600c209568ad1c91818f1667d98949c8736c141685d414')
sha256sums=('8cddc80ccbbb14a8a3d7fee1fc1795d7fcd647f4c7063ad95246f9ff24b407c7')

package() {
  local _arch="${CARCH}"
  [[ "${_arch}" == "armv7h" ]] && _arch="armv7h"
  local _zip="${srcdir}/tun2proxy-${_arch}.zip"

  bsdtar -xf "${_zip}" -C "${srcdir}"

  local _dir="${srcdir}"

  install -Dm755 "${_dir}/tun2proxy-bin" "${pkgdir}/usr/bin/tun2proxy"
  install -Dm755 "${_dir}/udpgw-server" "${pkgdir}/usr/bin/udpgw-server"

  install -Dm644 "${_dir}/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 "${srcdir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
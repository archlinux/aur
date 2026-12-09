# Maintainer: darkmagicsauce <caitlyn dot williams at proton dot me>
# shellcheck shell=bash disable=SC2034,SC2154,SC2164

pkgname=nodejs-lts-iron-bin
_pkgname=${pkgname%-bin}
pkgver=20.20.2
pkgrel=1
pkgdesc="Evented I/O for V8 javascript (LTS release: Iron)"
arch=('x86_64' 'armv7h' 'aarch64')
url="https://nodejs.org"
license=('MIT')
depends=( # deps based on Arch packaging - https://gitlab.archlinux.org/archlinux/packaging/packages/nodejs/-/blob/231a7c580bbff5d669110f39bb664b077a1ccebf/PKGBUILD
  'abseil-cpp'
  'ada'
  'brotli'
  'c-ares'
  'icu'
  'libffi'
  'libnghttp2'
  'libnghttp3'
  'libngtcp2'
  'libuv'
#  'llhttp'
  'openssl'
  'simdjson'
#  'simdutf'
#  'v8'
  'zlib'
  'zstd'
)

optdepends=('npm: nodejs package manager')
conflicts=("${_pkgname}" nodejs)
provides=("nodejs=$pkgver")

source_x86_64=("${_pkgname}_${pkgver}_x86_64.tar.xz::https://nodejs.org/dist/v${pkgver}/node-v${pkgver}-linux-x64.tar.xz")
source_armv7h=("${_pkgname}_${pkgver}_armv7h.tar.xz::https://nodejs.org/dist/v${pkgver}/node-v${pkgver}-linux-armv7l.tar.xz")
source_aarch64=("${_pkgname}_${pkgver}_aarch64.tar.xz::https://nodejs.org/dist/v${pkgver}/node-v${pkgver}-linux-arm64.tar.xz")

sha256sums_x86_64=("df770b2a6f130ed8627c9782c988fda9669fa23898329a61a871e32f965e007d")
sha256sums_armv7h=("f704ce75d9a194c30c378049b516000e49612c2f046ac83c7435eb33ec2926f0")
sha256sums_aarch64=("73093db209e4e9e09dd7d15a47aeaab1b74833830df03efa5f942a1122c5fa71")

package() {
	install -D -m755 "${srcdir}/node-v${pkgver}-linux-"*"/bin/node" -t "${pkgdir}/usr/bin/"
	cp -a "${srcdir}/node-v${pkgver}-linux-"*"/include" "${srcdir}/node-v${pkgver}-linux-"*"/share" "${pkgdir}/usr"
	install -Dm644 "${srcdir}/node-v${pkgver}-linux-"*"/LICENSE" -t "${pkgdir}/usr/share/licenses/${_pkgname}"
}

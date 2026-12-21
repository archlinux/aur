# Maintainer: sgar <swhaat in github>
# Contributor: jbpratt <jbpratt78 at gmail dot com>

pkgname=crc-bin
pkgver=2.66.0
pkgrel=1
pkgdesc="Red Hat CodeReady Containers is a tool that manages a local OpenShift 4.x cluster optimized for testing and development purposes"
url=https://github.com/code-ready/crc
arch=("x86_64" "aarch64")
provides=("crc")
depends=("firewalld" "libvirt" "networkmanager" "qemu-base")
license=("APACHE")

source_x86_64=("crc-v${pkgver}-linux-amd64.tar.xz::https://developers.redhat.com/content-gateway/rest/mirror/pub/cgw/crc/${pkgver}/crc-linux-amd64.tar.xz")
b2sums_x86_64=('7210e22c382ea6ec0bcb1549f5cc47dc0a4552c01450fd2e8665bce795e547ccc5188567859f40e2759068c936a891d08fb61eedd5e53aec00cf68010d5802e5')
b2sums_aarch64=('51a1e6a9db980e9c4cec9004d8809f2c13a9c332f941d4a32e0d6978313678626e7bd82459936ba9112905a360356524cb4c40ed967d82b6765f0bc333c25761')

source_aarch64=("crc-v${pkgver}-linux-arm64.tar.xz::https://developers.redhat.com/content-gateway/rest/mirror/pub/cgw/crc/${pkgver}/crc-linux-arm64.tar.xz")

package() {
  cd "${srcdir}/${pkgname%-*}-linux-${pkgver}-amd64"
  install -Dm755 crc "${pkgdir}/usr/bin/crc"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname%-*}/LICENSE"
}

# Maintainer: jandrus <jlandrus@protonmail.com>
pkgname=seebeck-node-bin
pkgver=0.2.4
pkgrel=1
pkgdesc="Seebeck stateless, strictly read-only HTTP GET Linux hardware telemetry daemon (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/jandrus/seebeck"
license=('AGPL-3.0-only')
depends=('glibc' 'hwdata') # hwdata: the names of AMD GPUs
optdepends=(
  'nvidia-utils: NVIDIA GPU telemetry via runtime-loaded libnvidia-ml.so.1'
)
provides=('seebeck-node')
conflicts=('seebeck-node')
backup=('etc/seebeck/node.toml')
install=seebeck-node.install
source_x86_64=("${url}/releases/download/v${pkgver}/seebeck-node-${pkgver}-x86_64-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/seebeck-node-${pkgver}-aarch64-linux-gnu.tar.gz")
sha256sums_x86_64=('6fc29c4577a5b246729e4638863428654e3f908af93603a7ca8dc3bf6247b8b2')
sha256sums_aarch64=('d6408b29e2761479c834a085c9b49514a0c877f4e7d6f994da8b2099c8c2db6f')

package() {
  install -Dm755 seebeck-node "${pkgdir}/usr/bin/seebeck-node"
  install -Dm644 node.toml "${pkgdir}/etc/seebeck/node.toml"
  install -Dm644 seebeck-node.service "${pkgdir}/usr/lib/systemd/system/seebeck-node.service"
  install -Dm644 seebeck-node.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-node.conf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}

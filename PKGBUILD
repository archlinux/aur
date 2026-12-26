# Maintainer: jandrus <jlandrus@protonmail.com>
pkgname=seebeck-node-bin
pkgver=0.2.2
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
sha256sums_x86_64=('3f9b0a77ee9eca964186293147f3a31aa6cca0e4dabab400c720a8a13f486046')
sha256sums_aarch64=('6a3da00c1af57c0bab163c8da8f7d358871bea5376868adbf7248d800636d2ac')

package() {
  install -Dm755 seebeck-node "${pkgdir}/usr/bin/seebeck-node"
  install -Dm644 node.toml "${pkgdir}/etc/seebeck/node.toml"
  install -Dm644 seebeck-node.service "${pkgdir}/usr/lib/systemd/system/seebeck-node.service"
  install -Dm644 seebeck-node.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-node.conf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}

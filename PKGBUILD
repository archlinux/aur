# Maintainer: jandrus <jlandrus@protonmail.com>
pkgname=seebeck-node-bin
pkgver=0.2.1
pkgrel=1
pkgdesc="Seebeck stateless, strictly read-only HTTP GET Linux hardware telemetry daemon (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/jandrus/seebeck"
license=('AGPL-3.0-only')
depends=('glibc')
optdepends=(
  'nvidia-utils: NVIDIA GPU telemetry via runtime-loaded libnvidia-ml.so.1'
  'hwdata: PCI ID database for human-friendly AMD GPU names'
)
provides=('seebeck-node')
conflicts=('seebeck-node')
backup=('etc/seebeck/node.toml')
install=seebeck-node.install
source_x86_64=("${url}/releases/download/v${pkgver}/seebeck-node-${pkgver}-x86_64-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/seebeck-node-${pkgver}-aarch64-linux-gnu.tar.gz")
sha256sums_x86_64=('5ec190aa24bb8d984782c3146452ab42b6fed6625c6f09c756696b47eb538248')
sha256sums_aarch64=('fd63285efda34cd87b348a45280a29e8b8c09dc22501f0d802d472f706a7cad1')

package() {
  install -Dm755 seebeck-node "${pkgdir}/usr/bin/seebeck-node"
  install -Dm644 node.toml "${pkgdir}/etc/seebeck/node.toml"
  install -Dm644 seebeck-node.service "${pkgdir}/usr/lib/systemd/system/seebeck-node.service"
  install -Dm644 seebeck-node.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-node.conf"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}

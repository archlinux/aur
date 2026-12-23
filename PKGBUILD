# Maintainer: Wyrd Company <support@wyrd.company>
pkgname='trowel-bin'
pkgver='0.4.0'
pkgrel=1
pkgdesc='Relay HTTP webhooks into NATS JetStream and JetStream messages out to HTTP or commands'
arch=('x86_64' 'aarch64')
url='https://github.com/wyrd-company/trowel'
license=('Apache-2.0')
provides=('trowel')
conflicts=('trowel')
options=('!strip')
install='trowel-bin.install'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://repo.wyrd.foo/artifacts/trowel/0.4.0/trowel_0.4.0_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://repo.wyrd.foo/artifacts/trowel/0.4.0/trowel_0.4.0_linux_aarch64.tar.gz")
sha256sums_x86_64=('37bb9fc66037f0ad8208c32c608543217052f7a94b52c142027e1c630bc6d240')
sha256sums_aarch64=('bc5c78a8bebf480c3547ac6d482ea9779e83ec47dae181187651adee682e64bf')

package() {
  install -Dm755 "${srcdir}/trowel" "${pkgdir}/usr/bin/trowel"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/trowel/README.md"
  install -Dm644 "${srcdir}/packaging/trowel.service" "${pkgdir}/usr/lib/systemd/system/trowel.service"
}

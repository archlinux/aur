# Maintainer: Wyrd Company <support@wyrd.company>
pkgname='trowel-bin'
pkgver='0.4.1'
pkgrel=1
pkgdesc='Relay HTTP webhooks into NATS JetStream and JetStream messages out to HTTP or commands'
arch=('x86_64' 'aarch64')
url='https://github.com/wyrd-company/trowel'
license=('Apache-2.0')
provides=('trowel')
conflicts=('trowel')
options=('!strip')
install='trowel-bin.install'
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://repo.wyrd.foo/artifacts/trowel/0.4.1/trowel_0.4.1_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://repo.wyrd.foo/artifacts/trowel/0.4.1/trowel_0.4.1_linux_aarch64.tar.gz")
sha256sums_x86_64=('0a974efb3c7ddceec3b7f374a0564c5e4af3e4f43d3e7d5e623a6f1b3ba1056c')
sha256sums_aarch64=('8a5d6d77bfd19428f2a4a77cae49c5d272a373503669e81a610c6c598e65fe42')

package() {
  install -Dm755 "${srcdir}/trowel" "${pkgdir}/usr/bin/trowel"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/README.md" "${pkgdir}/usr/share/doc/trowel/README.md"
  install -Dm644 "${srcdir}/packaging/trowel.service" "${pkgdir}/usr/lib/systemd/system/trowel.service"
}

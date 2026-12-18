# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=dopbase-bin
pkgver=0.2.5
pkgrel=1
pkgdesc="Lightweight self-hosted secrets manager in a single file"
arch=('x86_64' 'aarch64')
url="https://github.com/dopbase/dopbase"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/dopbase_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/dopbase_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('521360112565850880f5305602a570e7c57870a6ace8f98e0ca2a8bae0a231f5')
sha256sums_aarch64=('269ba64cfc3dc25f0fa765445c8c3963a9ef34e394b5dbf0d405b2439ea2e535')

package() {
  install -Dm755 "dopbase" "${pkgdir}/usr/bin/dopbase"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

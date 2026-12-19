# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mobius-bin
pkgver=0.24.2
pkgrel=1
pkgdesc="Hotline server"
arch=('x86_64' 'aarch64')
url="https://github.com/jhalter/mobius"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mobius_server_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mobius_server_Linux_arm64.tar.gz")
sha256sums_x86_64=('82974321a5fd066d658339a8b75919ca5410cfcfc31b85c442837dd4adc9ecf2')
sha256sums_aarch64=('a3669d12535265f2a53d62de05e16487d971932cb08c4509492fc66545e1aefc')

package() {
  install -Dm755 "mobius-hotline-server" "${pkgdir}/usr/bin/mobius-hotline-server"
  install -Dm644 "LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

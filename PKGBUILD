# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=deeporg-bin
pkgver=3.28.52
pkgrel=1
pkgdesc="DeepORG (formerly GraphJin) one AI agent for your whole organization: databases, APIs, files, and code over MCP"
arch=('x86_64' 'aarch64')
url="https://github.com/dosco/deeporg"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/deeporg_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/deeporg_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('bee30c2392c98d5046606023c323a3cfe60a4ea37da30ce713fccf000e057702')
sha256sums_aarch64=('4e5e8e6303ef53005c9661846e117ce58e08e5b3fe36db64958e73a222b97704')

package() {
  install -Dm755 "deeporg" "${pkgdir}/usr/bin/deeporg"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

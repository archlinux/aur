# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=agenvoy-bin
pkgver=1.5.1
pkgrel=1
pkgdesc="Local AI agent harness that runs continuously with auto-built tools, MCP and Ollama"
arch=('x86_64' 'aarch64')
url="https://github.com/pardnchiu/Agenvoy"
license=('AGPL-3.0-only')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/agen-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/agen-v${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('f846e343ee05f6948f98b1a039e52492dd9d9a9559b3fc41a8e76a9486dd42d9')
sha256sums_aarch64=('267d3e546e793472544aee93352374bcaa0dddf7ee0c37dea3a219e3b481e9db')

package() {
  install -Dm755 "agen" "${pkgdir}/usr/bin/agen"
  install -Dm644 "skills/skill-creator/license.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "skills/skill-creator/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

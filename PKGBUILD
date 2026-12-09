# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=toktrack-bin
pkgver=2.20.0
pkgrel=1
pkgdesc="Fast token and cost tracker for LLM coding tools"
arch=('x86_64' 'aarch64')
url="https://github.com/mag123c/toktrack"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/mag123c/toktrack/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/toktrack-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/toktrack-linux-arm64.tar.gz")
sha256sums=('5315058f302bf7aa21a1d9aa77973721b8b3e31c817f20eddeefd115321705e3')
sha256sums_x86_64=('7d77fca0434a20eb8135da5c3f949a74c7f8464fb5ab1f3f05c4f51ddb700fb7')
sha256sums_aarch64=('548f70c6d13655555580d2a2ee3763aa3645ae2d884ff03b6d2307ace5bb1f84')

package() {
  install -Dm755 "toktrack" "${pkgdir}/usr/bin/toktrack"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

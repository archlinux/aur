# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=1667-bin
pkgver=0.12.1
pkgrel=1
pkgdesc="Full-screen terminal environment for writing fiction with language models"
arch=('x86_64' 'aarch64')
url="https://github.com/1667-ai/1667"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tgz::${_dl}/1667-ai-linux-x64-${pkgver}.tgz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tgz::${_dl}/1667-ai-linux-arm64-${pkgver}.tgz")
sha256sums_x86_64=('ea03018d627b1a02628371e2e146da9caa00cae11ef7a199210af204a3251be2')
sha256sums_aarch64=('d655a825fb0a2177dc346b19459448abf860791e746697e64a1c103bccc37a0a')

package() {
  install -Dm755 "package/bin/1667" "${pkgdir}/usr/bin/1667"
  install -Dm644 "package/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

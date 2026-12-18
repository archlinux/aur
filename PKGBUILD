# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=3code-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Economical coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/capocasa/3code"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/3code-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/3code-linux-arm64.tar.gz")
sha256sums_x86_64=('535f95b33eab346ec3dde393b55187897a4b741f32f2cb9a68397d611507f92f')
sha256sums_aarch64=('67e3acf387bb029eced79be23e16cd4b8426be58c1b8e8d9a38c519efe047a7e')

package() {
  install -Dm755 "3code" "${pkgdir}/usr/bin/3code"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

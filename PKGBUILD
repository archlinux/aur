# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=mailtrap-local-bin
pkgver=0.5.2
pkgrel=1
pkgdesc="Local email sandbox and catcher with SMTP, web UI and JSON API"
arch=('x86_64' 'aarch64')
url="https://github.com/mailtrap/mailtrap-local"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/mailtrap-local_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/mailtrap-local_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b9c2f57297b5e563a14a6f93f5f32c177ebaf3c2faafb98791375c8ed01b8e25')
sha256sums_aarch64=('74deb53e0750eca5d57dc6f8909ad3531b4aa4f7fdfd6b8bd71b4e5f17b6fa49')

package() {
  install -Dm755 "mailtrap-local" "${pkgdir}/usr/bin/mailtrap-local"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

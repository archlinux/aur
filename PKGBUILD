# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=swarmcli-bin
pkgver=2.8.0
pkgrel=1
pkgdesc="A terminal UI for Docker Swarm that makes cluster state easier to see, understand, and reason about"
arch=('x86_64' 'aarch64')
url="https://github.com/eldara-tech/swarmcli"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/swarmcli_Linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/swarmcli_Linux_arm64.tar.gz")
sha256sums_x86_64=('cfdd38f481184c34b0600ab1d9b3f760cea3ab595f2cdd088ec84df3c6948d06')
sha256sums_aarch64=('3ed6a475362ecdcad1a83fb37d6fce821948ecfcd26ef81ebaea58f7766bba75')

package() {
  install -Dm755 "swarmcli" "${pkgdir}/usr/bin/swarmcli"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

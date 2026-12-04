# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=docker-credential-acr-env-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Docker credential helper for Azure Container Registry using environment credentials"
arch=('x86_64' 'aarch64')
url="https://github.com/chrismellard/docker-credential-acr-env"
license=('Apache-2.0')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/docker-credential-acr-env_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/docker-credential-acr-env_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('d84939dd0a9983f255d078d24744c70e1c8d1ce9e02a7d149c4f163a4d54b698')
sha256sums_aarch64=('b2d5149a27f3155976c59bf9fbb187fbfd4f702986ecf8a59fcde6795e1d81e9')

package() {
  install -Dm755 "docker-credential-acr-env" "${pkgdir}/usr/bin/docker-credential-acr-env"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

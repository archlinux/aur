# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=turbocrypt-bin
pkgver=0.9.11
pkgrel=1
pkgdesc="Encrypt and decrypt files, git repositories and directory trees"
arch=('x86_64' 'aarch64')
url="https://github.com/jedisct1/turbocrypt"
license=('MIT')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/turbocrypt_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/turbocrypt_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('b985ef9a59a78c8a10232db1f2c44bac8dc9c2a9a3afb9c610d5df631582735c')
sha256sums_aarch64=('5ef6c0e15f5979eb519a746f5eac499f237b363feb36757b611001dd5e7fb65b')

package() {
  install -Dm755 "turbocrypt" "${pkgdir}/usr/bin/turbocrypt"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

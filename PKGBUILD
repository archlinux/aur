# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ethrex-bin
pkgver=34.0.0
pkgrel=1
pkgdesc="Minimal, modular Ethereum protocol implementation in Rust"
arch=('x86_64' 'aarch64')
url="https://github.com/lambdaclass/ethrex"
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'libstdc++' 'openssl-3')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/lambdaclass/ethrex/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/ethrex-linux-x86_64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/ethrex-linux-aarch64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('59ac88c1a07d5cc71370a70ab9c43213a90d30563a3a5c54b8371a29bafb7b99')
sha256sums_aarch64=('1643c8ba7ff02b82a744d734bd167bd3db97a5aefe4e53426db869c2a458c2dd')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/ethrex"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

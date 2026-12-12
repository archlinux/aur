# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=okf-agent-memory-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Git-native persistent memory for AI coding agents"
arch=('x86_64' 'aarch64')
url="https://github.com/okf-memory/okf-agent-memory"
license=('MIT')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/okf-memory/okf-agent-memory/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64::${_dl}/okf-linux-amd64")
source_aarch64=("${pkgname}-${pkgver}-aarch64::${_dl}/okf-linux-arm64")
sha256sums=('8de41d98bcdfca0d6a0399820f4d79e0738ff53a5fb04d605d1ecad7871cbafb')
sha256sums_x86_64=('1713591cdbd2f148cb0b215ef32e92de5ddf2d0a66c087161bd6f6f3d92676f0')
sha256sums_aarch64=('d0d7a0bb126fcb89fe61f72daf85fca3fb9cd689c8e019d451122a5ea3814cf6')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/okf"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

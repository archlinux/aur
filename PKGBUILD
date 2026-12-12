# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kronk-bin
pkgver=1.33.4
pkgrel=1
pkgdesc="Hardware-accelerated local inference in Go with llama.cpp, whisper.cpp and stable-diffusion.cpp"
arch=('x86_64' 'aarch64')
url="https://github.com/ardanlabs/kronk"
license=('Apache-2.0')
depends=('glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/kronk_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/kronk_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('6330881e1d8fc278571925a0630d488690d30e9454bffeb71ffbef4f7b61f0f6')
sha256sums_aarch64=('e368ba92b7285746acd2075452bf03160fb05784674859bf1e326f098275dc96')

package() {
  install -Dm755 "kronk" "${pkgdir}/usr/bin/kronk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

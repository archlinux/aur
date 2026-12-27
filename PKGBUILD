# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=kronk-bin
pkgver=1.33.5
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
sha256sums_x86_64=('741dbe2a2f67ffa99b79b0bc0a39dcc388ac5ea96fd34652c2f1bba5db33374f')
sha256sums_aarch64=('2199f538373237d400483c34a369edca5b23f304f2e89a8e0027db43a821a746')

package() {
  install -Dm755 "kronk" "${pkgdir}/usr/bin/kronk"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

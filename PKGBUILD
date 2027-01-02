# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsvelte-bin
pkgver=0.16.0
pkgrel=1
pkgdesc="Rust-powered Svelte compiler and tooling"
arch=('x86_64' 'aarch64')
url="https://github.com/baseballyama/rsvelte"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/baseballyama/rsvelte/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rsvelte-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rsvelte-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('04c19e133e48dab0970673da2ae83eed4ebbd7b511a5ff380fc184b8d8368ba0')
sha256sums_x86_64=('4daa6f2b4756e9fd19a03352017fc8f8a2233504795f3195a63258a951b52aaa')
sha256sums_aarch64=('54b0b6a377805dedd085e277bec0a25c5f96d93a90b081666a23892983b2d5bd')

package() {
  install -Dm755 "./rsvelte" "${pkgdir}/usr/bin/rsvelte"
  install -Dm755 "./rsvelte-content-mapper" "${pkgdir}/usr/bin/rsvelte-content-mapper"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

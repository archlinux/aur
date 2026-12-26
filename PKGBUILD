# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rsvelte-bin
pkgver=0.10.0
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
sha256sums_x86_64=('6eabf599e0257f7faecb0edc34b0257e65ce4a8b4fdffe08bd0e5955e1ccef83')
sha256sums_aarch64=('f6a7d357df664bdb3003cdcc8a3d0e13d7b6b266fc02c8158be81fe2a1c8fe2d')

package() {
  install -Dm755 "./rsvelte" "${pkgdir}/usr/bin/rsvelte"
  install -Dm755 "./rsvelte-svelte-content-mapper" "${pkgdir}/usr/bin/rsvelte-svelte-content-mapper"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

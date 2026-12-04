# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=debian-lsp-bin
pkgver=0.1.7
pkgrel=1
pkgdesc="Language Server Protocol implementation for Debian files (control, changelog, copyright, etc)"
arch=('x86_64' 'aarch64')
url="https://github.com/jelmer/debian-lsp"
# Upstream is dual-licensed MIT OR Apache-2.0 (Cargo.toml) and ships no MIT text; distributed under Apache-2.0.
license=('Apache-2.0')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64-debian-lsp::${_dl}/debian-lsp-linux-x64")
source_aarch64=("${pkgname}-${pkgver}-aarch64-debian-lsp::${_dl}/debian-lsp-linux-arm64")
sha256sums_x86_64=('e9ce73d6134d3863e9fb3e66c4a646b6da9d358934439b723211958997b5f5b9')
sha256sums_aarch64=('6c5ac96d8058e8a91900a6eb980a7ad5bd4de140051eedc7af023846d15241c4')

package() {
  install -Dm755 "${pkgname}-${pkgver}-${CARCH}-debian-lsp" "${pkgdir}/usr/bin/debian-lsp"
}

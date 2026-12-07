# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=trnovel-bin
pkgver=0.19.1
pkgrel=1
pkgdesc="A terminal novel reader for local and network novels, with AI-assisted book-source generation"
arch=('x86_64' 'aarch64')
url="https://github.com/yexiyue/TRNovel"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_tag="trnovel-v${pkgver}"
_dl="${url}/releases/download/${_tag}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/trnovel-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/trnovel-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('8da85be1fb5239962e46d33798bc2d9a01da39b3b555a09bcf157ba94290353e')
sha256sums_aarch64=('d6592b5f1434ad41af8a3b67270b2cdcd4910e3ffdd1ac45122eab5b20ea0951')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="trnovel-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="trnovel-aarch64-unknown-linux-musl" ;;
  esac
  cd "$_dir"
  install -Dm755 "trnovel" "${pkgdir}/usr/bin/trnovel"
  install -Dm755 "trn" "${pkgdir}/usr/bin/trn"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rss-funnel-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Self-hosted RSS multi-tool"
arch=('x86_64' 'aarch64')
url="https://github.com/shouya/rss-funnel"
license=('GPL-3.0-only')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/rss-funnel-${pkgver}-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/rss-funnel-${pkgver}-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('ea68e6515cd77065512c685b82007a32682ec4e02c2663dfece2542c25ee2239')
sha256sums_aarch64=('020e1bee3cfc2a4409c4e6fe6f5acad019f4ac4d77a06eabf6f6668f54f2d5e9')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rss-funnel-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="rss-funnel-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/rss-funnel" "${pkgdir}/usr/bin/rss-funnel"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

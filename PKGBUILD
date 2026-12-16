# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=ipatool-rs-bin
pkgver=0.5.0
pkgrel=1
pkgdesc="TUI and CLI for searching and downloading iOS App Store IPA files, including older versions"
arch=('x86_64' 'aarch64')
url="https://github.com/Kosthi/ipatool-rs"
license=('MIT')
depends=('glibc' 'libgcc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'ipatool' 'ipatool-bin')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.xz::${_dl}/ipatool-rs-x86_64-unknown-linux-gnu.tar.xz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.xz::${_dl}/ipatool-rs-aarch64-unknown-linux-gnu.tar.xz")
sha256sums_x86_64=('d29386db8bf9e4aa4e47ec279c9d71c8a620a25042374de2698e6e38c92285a8')
sha256sums_aarch64=('282bda27d9684332c02bb23c474c6947c31ed4344378e4c0da673adc440ffc30')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="ipatool-rs-x86_64-unknown-linux-gnu" ;;
    aarch64) _dir="ipatool-rs-aarch64-unknown-linux-gnu" ;;
  esac
  install -Dm755 "${_dir}/ipatool" "${pkgdir}/usr/bin/ipatool"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

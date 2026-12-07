# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=tmpmail-cli-bin
pkgver=0.3.8
pkgrel=1
pkgdesc="Disposable email addresses from the terminal, with verification code extraction"
arch=('x86_64' 'aarch64')
url="https://github.com/qorvyx/tmpmail"
license=('GPL-3.0-or-later')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}" 'tmpmail' 'tmpmail-git')
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/tmpmail-${pkgver}-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/tmpmail-${pkgver}-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('1ecb0bb1dd88296708d600f237da2c2c23da0f863e8c3bd49ae54db7683de4aa')
sha256sums_aarch64=('5f5118b98f9c32157b47070b87e406f6facefe4c4a03334e5ce371aa579fc303')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="tmpmail-${pkgver}-x86_64-unknown-linux-musl" ;;
    aarch64) _dir="tmpmail-${pkgver}-aarch64-unknown-linux-musl" ;;
  esac
  install -Dm755 "${_dir}/tmpmail" "${pkgdir}/usr/bin/tmpmail"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

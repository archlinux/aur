# Maintainer: futpib <futpib@gmail.com>

pkgname=acli-bin
pkgver=1.4.0
pkgrel=1
pkgdesc="Software to interact with Atlassian Cloud from the terminal"
arch=('x86_64' 'aarch64')
url="https://developer.atlassian.com/cloud/acli/"
license=('custom')
provides=('acli')
conflicts=('acli')

source_x86_64=("https://acli.atlassian.com/linux/${pkgver}-stable/acli_${pkgver}-stable_linux_amd64.tar.gz")
source_aarch64=("https://acli.atlassian.com/linux/${pkgver}-stable/acli_${pkgver}-stable_linux_arm64.tar.gz")

sha256sums_x86_64=('a2129c8712cb26808831614c12b02300bf643a22e3ffb7914f31a9548c19d2b5')
sha256sums_aarch64=('adc3cc903407845f7ce2ec9dda15dce0b979f646dfd75b3450b5723f7a5adf7c')

package() {
  local _arch
  case "$CARCH" in
    x86_64)  _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
    *) echo "unsupported architecture: $CARCH" >&2; return 1 ;;
  esac

  install -Dm755 "acli_${pkgver}-stable_linux_${_arch}/acli" "$pkgdir/usr/bin/acli"
}

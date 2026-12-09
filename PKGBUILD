# Maintainer: futpib <futpib@gmail.com>

pkgname=acli-bin
pkgver=1.3.42
pkgrel=1
pkgdesc="Software to interact with Atlassian Cloud from the terminal"
arch=('x86_64' 'aarch64')
url="https://developer.atlassian.com/cloud/acli/"
license=('custom')
provides=('acli')
conflicts=('acli')

source_x86_64=("https://acli.atlassian.com/linux/${pkgver}-stable/acli_${pkgver}-stable_linux_amd64.tar.gz")
source_aarch64=("https://acli.atlassian.com/linux/${pkgver}-stable/acli_${pkgver}-stable_linux_arm64.tar.gz")

sha256sums_x86_64=('140d0a3a688cec7e1aa209a3592b129669ce983109da063c3539b4a930021967')
sha256sums_aarch64=('5342418e889b5f90f7d6f7c66ecb8049f3d2429eaddbf0913cb78682139010b7')

package() {
  local _arch
  case "$CARCH" in
    x86_64)  _arch=amd64 ;;
    aarch64) _arch=arm64 ;;
    *) echo "unsupported architecture: $CARCH" >&2; return 1 ;;
  esac

  install -Dm755 "acli_${pkgver}-stable_linux_${_arch}/acli" "$pkgdir/usr/bin/acli"
}

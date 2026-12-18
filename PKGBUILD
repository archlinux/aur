# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=rustqc-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Fast quality control tools for genomic sequencing data"
arch=('x86_64' 'aarch64')
url="https://github.com/seqeralabs/RustQC"
license=('GPL-3.0-only')
depends=('freetype2' 'glibc' 'libgcc' 'libstdc++')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/rustqc-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/rustqc-linux-aarch64.tar.gz")
sha256sums_x86_64=('55cf3cbbda5affcb1ba588e8fe97ea0d5220fe3ccd297ef7e4aca35bc99bf358')
sha256sums_aarch64=('0a488d6064601656ca45540ec8caf3c9dd6c6f9b3bf7fd40331d436ed6b230be')

package() {
  local _dir
  case $CARCH in
    x86_64) _dir="rustqc-linux-x86_64" ;;
    aarch64) _dir="rustqc-linux-aarch64" ;;
  esac
  install -Dm755 "${_dir}/rustqc" "${pkgdir}/usr/bin/rustqc"
  install -Dm644 "${_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

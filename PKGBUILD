# Maintainer: Glucy2 <glucy-2@outlook.com>

_pkgname=ifrextractor-rs
pkgname=${_pkgname}-bin
pkgver="1.7.0"
pkgrel="1"
pkgdesc="Rust utility to extract UEFI IFR data found in a binary file into human-readable text. (Binary Package)"
arch=('x86_64')
url="https://github.com/LongSoft/IFRExtractor-RS"
license=('BSD-2-Clause')
conflicts=("${_pkgname}")
provides=("${_pkgname}")

source_x86_64=("https://github.com/LongSoft/IFRExtractor-RS/releases/download/v${pkgver}/ifrextractor_${pkgver}_linux.zip")

sha256sums_x86_64=('40bfc2db83ea719a25df8f7961772d6a9dc6efa2c136fa74e033d5aaecc4faaf')

package() {
    install -Dm755 "./ifrextractor" "${pkgdir}/usr/bin/ifrextractor"
}

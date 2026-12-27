# Maintainer: Kemel Zaidan <kemelzaidan at gmail dot com>
pkgname=kingfisher-bin
_name=kingfisher
pkgver=2.25.0
pkgrel=1
pkgdesc="Blazingly fast secret‑scanning and validation tool built in Rust. Pre-compiled."
arch=("i686" "x86_64" "aarch64")
license=("Apache-2.0")
url="https://github.com/mongodb/kingfisher"
conflicts=(kingfisher)
depends=('qt6-websockets')

source_x86_64=("${url}/releases/download/v${pkgver}/${_name}-linux-x64.tgz")
source_i686=("${url}/releases/download/v${pkgver}/${_name}-linux-x64.tgz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_name}-linux-arm64.tgz")

sha256sums_i686=('b228b9c0a16a0e41ea8fb55fc9fe07fe45424508fa350a2833226a971988c9aa')
sha256sums_x86_64=('b228b9c0a16a0e41ea8fb55fc9fe07fe45424508fa350a2833226a971988c9aa')
sha256sums_aarch64=('eda0b5d1b40bd5e71c236bea51f070c25fd05dbd1fb7f3e5916428fab0fec95a')

package() {
    install -Dm0755 -t "${pkgdir}/usr/bin/" "${_name}"
}

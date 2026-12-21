# Maintainer: Thibaut Melen <contact at qrcode-ai dot com>
# SPDX-License-Identifier: 0BSD

pkgname=qrcode-barcode-scanner-bin
pkgver=0.14.0
pkgrel=1
pkgdesc='Command-line QR code and barcode scanner with QR quality diagnostics'
arch=('x86_64' 'aarch64')
url='https://qrcode-ai.com/en-US/qr-code-scanner/cli'
license=('MIT AND Apache-2.0')
depends=('glibc')
provides=("qrcode-barcode-scanner=$pkgver")
# The independent qrscan-bin package provides qrscan and owns /usr/bin/qrscan.
conflicts=('qrcode-barcode-scanner' 'qrscan')
options=('!strip' '!debug')

_archive="qrcode-barcode-scanner-cli-$pkgver-$CARCH-unknown-linux-gnu"
_release="https://github.com/qrcode-ai-com/qrcode-barcode-scanner-rust/releases/download/v$pkgver"
source_x86_64=("$_release/qrcode-barcode-scanner-cli-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_release/qrcode-barcode-scanner-cli-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('009bb8400c5bf9838794d221c139da22663a6478ad4316e6021fcea689eaaacb')
sha256sums_aarch64=('e491f655847890100e7ea4f163d3051763774ad5e9221ee1894c6b2e0f64500b')

package() {
  cd "$srcdir/$_archive" || return
  install -Dm755 qrscan "$pkgdir/usr/bin/qrscan"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE LICENSE-APACHE-2.0 NOTICE THIRD-PARTY.md THIRD-PARTY-LICENSES.txt \
    COPYRIGHT-rust-std.html LICENSING.md SOURCE.md build-info.json
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

# Maintainer: Thibaut Melen <contact at qrcode-ai dot com>
# SPDX-License-Identifier: 0BSD

pkgname=qrcode-barcode-scanner-bin
pkgver=0.15.0
pkgrel=1
pkgdesc='Read QR codes, Data Matrix and barcodes from images on the command line (qrscan)'
arch=('x86_64' 'aarch64')
url='https://qrcode-ai.com/en-US/qr-code-scanner/cli'
license=('MIT AND Apache-2.0 AND ISC')
depends=('glibc')
optdepends=('jq: pick the text of each code from the JSON report')
provides=("qrcode-barcode-scanner=$pkgver")
# The independent qrscan-bin package provides qrscan and owns /usr/bin/qrscan.
conflicts=('qrcode-barcode-scanner' 'qrscan')
options=('!strip' '!debug')

_archive="qrcode-barcode-scanner-cli-$pkgver-$CARCH-unknown-linux-gnu"
_release="https://github.com/qrcode-ai-com/qrcode-barcode-scanner-rust/releases/download/v$pkgver"
source_x86_64=("$_release/qrcode-barcode-scanner-cli-$pkgver-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_release/qrcode-barcode-scanner-cli-$pkgver-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f9d4b6c0bdf707cf36b7949f1c410238a5fdf03ba9be90752a130a0bee1dc692')
sha256sums_aarch64=('eb2b2fb096125c97ac1aca24c8bd7321d458388e121c6d8d23171ab2014be968')

package() {
  cd "$srcdir/$_archive" || return
  install -Dm755 qrscan "$pkgdir/usr/bin/qrscan"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE LICENSE-APACHE-2.0 NOTICE THIRD-PARTY.md THIRD-PARTY-LICENSES.txt \
    COPYRIGHT-rust-std.html LICENSING.md SOURCE.md build-info.json
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

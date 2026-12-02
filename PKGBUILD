# Maintainer: Rodney Osodo <socials@rodneyosodo.com>

pkgname=absmach-coap-cli-bin
pkgver=0.4.1
pkgrel=1
pkgdesc='CLI client for CoAP'
arch=(x86_64 aarch64)
url='https://github.com/absmach/coap-cli'
license=(Apache-2.0)
provides=(coap-cli)
conflicts=(coap-cli coap-cli-bin coap-cli-git)
options=(!strip !debug)
source=("coap-cli-$pkgver-LICENSE::https://raw.githubusercontent.com/absmach/coap-cli/v$pkgver/LICENSE")
source_x86_64=("coap-cli-$pkgver-linux-amd64::https://github.com/absmach/coap-cli/releases/download/v$pkgver/coap-cli-linux-amd64")
source_aarch64=("coap-cli-$pkgver-linux-arm64::https://github.com/absmach/coap-cli/releases/download/v$pkgver/coap-cli-linux-arm64")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4')
sha256sums_x86_64=('ae2b723f44de6aa9d2ae6ac88920b41cc1cef35c97a0dd114ec3b2c4ad270ee3')
sha256sums_aarch64=('46f600ae736cf4e9510036abcada7315f5393381f2b9f5b8f26d479ad312a642')

package() {
  local arch_suffix=amd64
  [ "$CARCH" = aarch64 ] && arch_suffix=arm64

  install -Dm755 "$srcdir/coap-cli-$pkgver-linux-$arch_suffix" "$pkgdir/usr/bin/coap-cli"
  install -Dm644 "$srcdir/coap-cli-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

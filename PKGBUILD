pkgname=pocketbase-bin
pkgver=0.43.0
pkgrel=1
pkgdesc='Open Source realtime backend in 1 file'
arch=(x86_64 aarch64 armv7h)
url='https://pocketbase.io'
license=(MIT)
provides=(pocketbase)
conflicts=(pocketbase)
_src='https://ganigeorgiev.com/meta/pocketbase/pocketbase/download'
source_x86_64=("${_src}/v${pkgver}/pocketbase_${pkgver}_linux_amd64.zip")
source_aarch64=("${_src}/v${pkgver}/pocketbase_${pkgver}_linux_arm64.zip")
source_armv7h=("${_src}/v${pkgver}/pocketbase_${pkgver}_linux_armv7.zip")
sha256sums_x86_64=('ee919171755ee3fadec1dbf127010263157b6390fb4b1158902a5b1d8a816156')
sha256sums_aarch64=('81c07246885c3f257f6b325b65fb9658341e576bbb638cc0eedc1059849a169b')
sha256sums_armv7h=('1aba30dbbf7f96b9cf49f1216820fc2658ea4a70411e0056600728d9f345440b')
package() {
  install -Dm755 pocketbase -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

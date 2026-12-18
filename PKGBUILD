pkgname=pocketbase-bin
pkgver=0.43.2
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
sha256sums_x86_64=('ad75acc4f76c442cc9e3dea5ba412df7cf913736ce84c9daa88034742729c3fc')
sha256sums_aarch64=('ea2bb27b116a6a7b3189ade3c1f1e1e02112bd34d22f60835d9e9300fa6b3301')
sha256sums_armv7h=('75bedb97017d3717bc11a745d824e883e2548c3d97b6cddc5d4f5ea61e9a647f')
package() {
  install -Dm755 pocketbase -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

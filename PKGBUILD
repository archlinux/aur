# Maintainer: tee < teeaur at duck dot com >
pkgname=fastclaw-bin
pkgver=1.7.6
pkgrel=1
pkgdesc="A lightweight AI Agent runtime written in Go"
arch=(x86_64)
url="https://fastclaw.ai"
license=(LicenseRef-custom)
provides=(fastclaw)
conflicts=(fastclaw)
_src="https://github.com/fastclaw-ai/fastclaw"
source=("$_src/raw/v$pkgver/LICENSE")
source_x86_64=("$pkgname-$pkgver.tgz::$_src/releases/download/v$pkgver/fastclaw_linux_amd64.tar.gz")
b2sums=('4fa4594f235c4aa6dd9d9b8bd5ac1f50aff58c27762fb9bdc3cf399bf51223846c22059ff11f30eab6bfa8122559f0471aadc6bb2c3339982c0d250fdcefe83e')
b2sums_x86_64=('ae377c236823fe49d8ad0c6377add9e09654b10d703e07cd4f7ab8a26ae4d3c861700933e2a3df6f0c4235da0e95d9d3db54df5fdd61668b72e534e321c93618')

package() {
  install -Dm755 fastclaw -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

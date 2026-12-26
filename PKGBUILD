# Maintainer: tee < teeaur at duck dot com >
pkgname=fastclaw-bin
pkgver=1.7.8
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
b2sums_x86_64=('f703a8afaeeca785444988a669bd491a7dc5cb34c150fe95f78aaab3b4d00b8ea1e0af8352dd200b60964b99b5748e7b20274372b7a43ba765fc27fb292921fa')

package() {
  install -Dm755 fastclaw -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

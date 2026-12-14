# Maintainer: tee < teeaur at duck dot com >
pkgname=fastclaw-bin
pkgver=1.7.7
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
b2sums_x86_64=('2db6b2bd4ffed25c4a8b2f0405046c0c3adef922eccc05b68f7663ec50b6b23e9a032832deca5de8b9210a7321d88bf130bd1a183f5a248e0dabadc3c782451c')

package() {
  install -Dm755 fastclaw -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

# Maintainer: tee < teeaur at duck dot com >
pkgname=microclaw-bin
pkgver=1.8.6
pkgrel=1
pkgdesc="🦀An agentic AI assistant that lives in your chats, inspired by nanoclaw🦀"
arch=(aarch64 x86_64)
url="https://microclaw.org"
license=(MIT)
provides=(microclaw)
conflicts=(microclaw)
_src="https://github.com/microclaw/microclaw"
source=("$_src/raw/v$pkgver/LICENSE")
options=(!strip)
source_x86_64=("$_src/releases/download/v$pkgver/microclaw-$pkgver-x86_64-linux-gnu.tar.gz")
source_aarch64=("$_src/releases/download/v$pkgver/microclaw-$pkgver-aarch64-linux-gnu.tar.gz")
sha256sums=('2e52d427ec083fc47138b0c31adf13ee1a0797da0016977982972f269ae2eaaf')
sha256sums_aarch64=('50c09c6d126fe3a2a23091d1bff27e15cdf0a76c3f3e61299f40083c6cfccafa')
sha256sums_x86_64=('2e7a0d4886e9c38443e1c31d1924095fd253805347d839105e3c284d0fee54f5')

package() {
  install -Dm755 microclaw -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

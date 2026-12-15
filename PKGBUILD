# Maintainer: tee < teeaur at duck dot com >
pkgname=microclaw-bin
pkgver=1.8.7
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
sha256sums_aarch64=('a68a9dc661d54cadee5f06037edb6d12392dd8192c8161395911f01d64f81142')
sha256sums_x86_64=('c5469205cc1d979601c3ed02add5605d11d25d5e8cdb7d38fde7f4cad004f166')

package() {
  install -Dm755 microclaw -t "$pkgdir/usr/bin/"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

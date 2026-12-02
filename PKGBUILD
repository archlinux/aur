# Maintainer: LIghtJUNction <lightjunction dot me at gmail dot com>
pkgname=aigate-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Assembly AI gateway with protocol adapters, API keys, and durable billing'
arch=('x86_64')
url='https://github.com/asmrsh/aigate'
license=('MIT')
optdepends=('stunnel: TLS proxy for HTTPS upstreams and clients')
provides=("aigate=$pkgver")
conflicts=('aigate')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/aigate-$pkgver.tar.gz")
sha256sums=('8ad6f4a850654beca18e0ddb1c9ff5e1184416b4c14e0a3c372facc30e515982')

package() {
  local docdir="$pkgdir/usr/share/doc/aigate"

  install -Dm755 "$srcdir/aigate" "$pkgdir/usr/bin/aigate"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$docdir" "$srcdir/README.md" "$srcdir/aigate.conf.example"
  install -Dm644 -t "$docdir/docs" "$srcdir/docs/"*.md
  install -Dm644 -t "$docdir/deploy" "$srcdir/deploy/"*.conf.example
}

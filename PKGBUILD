# Maintainer: Project maintainers
pkgname=recursh-relay-bin
pkgver=0.0.11
pkgrel=1
pkgdesc='Zero-knowledge discovery, blind relay, and optional bounded mailbox server for Recursh'
url=https://github.com/jmylchreest/recursh
arch=(x86_64)
license=(MIT)
depends=(glibc libgcc)
provides=("recursh-relay=$pkgver")
conflicts=(recursh-relay)
options=('!strip' '!debug')

source=(recursh-relay-bin-0.0.11-x86_64-recursh-relay-x86_64-unknown-linux-gnu.tar.xz::https://github.com/jmylchreest/recursh/releases/download/v0.0.11/recursh-relay-x86_64-unknown-linux-gnu.tar.xz)
sha256sums=(28661671cb00517d57bab178584ba5dcd300169938cfc3cec386ae4b8eb1231a)

package() {
  install -Dm755 "$srcdir/recursh-relay-x86_64-unknown-linux-gnu/recursh-relay" "$pkgdir/usr/bin/recursh-relay"
  install -Dm644 "$srcdir/recursh-relay-x86_64-unknown-linux-gnu/LICENSE" "$pkgdir/usr/share/licenses/recursh-relay-bin/LICENSE"
  install -Dm644 "$srcdir/recursh-relay-x86_64-unknown-linux-gnu/README.md" "$pkgdir/usr/share/doc/recursh-relay/README.md"
}

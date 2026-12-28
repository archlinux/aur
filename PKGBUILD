# Maintainer: Project maintainers
pkgname=recursh-bin
pkgver=0.0.9
pkgrel=1
pkgdesc='Encrypted shell history with interactive search and optional sharing across devices'
url=https://github.com/jmylchreest/recursh
arch=(x86_64)
license=(MIT)
depends=(glibc libgcc)
optdepends=('zsh: interactive history integration' 'keyutils: passphrase session cache' 'org.freedesktop.secrets: automatic key storage')
provides=("recursh=$pkgver")
conflicts=(recursh recursh-git)
options=('!strip' '!debug')

source=(recursh-bin-0.0.9-x86_64-recursh-cli-x86_64-unknown-linux-gnu.tar.xz::https://github.com/jmylchreest/recursh/releases/download/v0.0.9/recursh-cli-x86_64-unknown-linux-gnu.tar.xz)
sha256sums=(194e9a115b183b54b327731a5b34ecf8c1c7ff2e1034387575cf13b106cd10c5)

package() {
  install -Dm755 "$srcdir/recursh-cli-x86_64-unknown-linux-gnu/recursh" "$pkgdir/usr/bin/recursh"
  install -Dm644 "$srcdir/recursh-cli-x86_64-unknown-linux-gnu/LICENSE" "$pkgdir/usr/share/licenses/recursh-bin/LICENSE"
  install -Dm644 "$srcdir/recursh-cli-x86_64-unknown-linux-gnu/README.md" "$pkgdir/usr/share/doc/recursh/README.md"
}

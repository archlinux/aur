# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=recursh-bin
pkgver=0.0.3
pkgrel=1
pkgdesc='Local encrypted shell history with Indicis search (prebuilt binary)'
arch=('x86_64')
url='https://github.com/jmylchreest/recursh'
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=('zsh: interactive history integration' 'keyutils: passphrase session cache' 'org.freedesktop.secrets: automatic key storage')
provides=("recursh=$pkgver")
conflicts=('recursh' 'recursh-git')
options=('!strip' '!debug')
_archive="recursh-cli-${CARCH}-unknown-linux-gnu"
source=("recursh-$pkgver-$CARCH.tar.xz::$url/releases/download/v$pkgver/$_archive.tar.xz")
sha256sums=('5676ec1a960e424365b4a851eaee6996d195fded5331b145df240f187a727afe')

package() {
    cd "$srcdir/$_archive"
    install -Dm755 recursh "$pkgdir/usr/bin/recursh"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/recursh/README.md"
}

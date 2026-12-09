pkgname=wayloupe
pkgver=0.1.1
pkgrel=2
pkgdesc='A Wayland screen magnifier with lens and fullscreen modes (release binary)'
arch=('x86_64')
url='https://github.com/jmylchreest/wayloupe'
license=('MIT')
depends=('glibc' 'libgcc')
conflicts=('wayloupe-git')
options=('!strip' '!debug')
_archive="wayloupe-v${pkgver}-x86_64-unknown-linux-gnu"
source=("$url/releases/download/v$pkgver/$_archive.tar.gz" LICENSE)
sha256sums=('41ec296cdfa3677abdfe9f3a85324596a171160bff6ee14cdd814ec08b567fe9' 'da106d17d8b5f2bf746fc85325502fbb2f5d71698448dbfbeab28dfaa9c129eb')

package() {
    cd "$srcdir/$_archive"
    install -Dm755 wayloupe "$pkgdir/usr/bin/wayloupe"
    install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 README.md "$pkgdir/usr/share/doc/wayloupe/README.md"
}

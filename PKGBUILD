# Maintainer: tr0llslay3r <https://github.com/tr0llslay3r>
pkgname=snazzgit-bin
pkgver=0.4.0
pkgrel=2
pkgdesc="A snazzy cross-platform Git GUI client"
arch=('x86_64')
url="https://github.com/tr0llslay3r/SnazzGit"
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'glib2' 'openssl-3')
provides=('snazzgit')
conflicts=('snazzgit' 'snazzgit-git')
source=("${url}/releases/download/v${pkgver}/snazzgit_${pkgver}_amd64.deb")
sha256sums=('29e88b9aac0a0d7766aa46c6eeb32fc2c140013a73400d9fbfbcd94c6435088a')

package() {
  bsdtar -xf data.tar.* -C "$pkgdir/"

  # Install license
  install -Dm644 "$pkgdir/usr/share/doc/snazzgit/copyright" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE" 2>/dev/null || true
}

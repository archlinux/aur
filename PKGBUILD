pkgname=opencode-git-bin
pkgver=2.7.0.r295.gb6804b4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r295.gb6804b4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r295.gb6804b4/opencode-git-2.7.0.r295.gb6804b4-1-x86_64.pkg.tar.zst")
sha256sums=('1b0a257859d6dfb6732f9f9f799fdd06bd906180ecac3c3ae8eee7b1f2c5f76e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r295.gb6804b4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

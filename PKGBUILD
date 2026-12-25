pkgname=opencode-git-bin
pkgver=2.6.7.r356.gc2001fb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r356.gc2001fb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r356.gc2001fb/opencode-git-2.6.7.r356.gc2001fb-1-x86_64.pkg.tar.zst")
sha256sums=('6caf03ffcdcd3d1a3ce1da9c528d7c22db7de7a5bc50b98b732a6966454d13af')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r356.gc2001fb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

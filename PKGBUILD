pkgname=opencode-git-bin
pkgver=2.6.6.r720.g6d2a5ab
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r720.g6d2a5ab-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r720.g6d2a5ab/opencode-git-2.6.6.r720.g6d2a5ab-1-x86_64.pkg.tar.zst")
sha256sums=('7df2ecb17de699e87ea028530c256d953b8ff9a6acbec24d4cc2905e6ae4e429')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r720.g6d2a5ab-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

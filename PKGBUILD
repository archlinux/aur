pkgname=opencode-git-bin
pkgver=2.6.7.r693.gc4660c3
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r693.gc4660c3-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r693.gc4660c3/opencode-git-2.6.7.r693.gc4660c3-1-x86_64.pkg.tar.zst")
sha256sums=('8b11a58935474db154faa74f9369d528bf8c7c236fc9da08d6d3ba85639084a0')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r693.gc4660c3-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

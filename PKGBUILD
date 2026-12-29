pkgname=opencode-git-bin
pkgver=2.6.7.r651.g404acf4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r651.g404acf4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r651.g404acf4/opencode-git-2.6.7.r651.g404acf4-1-x86_64.pkg.tar.zst")
sha256sums=('5fd1cfe73ed935a5bcc3250c0efd7cbf37067aca21907b62337922c43412c70c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r651.g404acf4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

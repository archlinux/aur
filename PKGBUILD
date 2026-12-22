pkgname=opencode-git-bin
pkgver=2.6.6.r673.gcbb2af0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r673.gcbb2af0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r673.gcbb2af0/opencode-git-2.6.6.r673.gcbb2af0-1-x86_64.pkg.tar.zst")
sha256sums=('3c85e50984e0636f17ef0ef5a15cc54ccfd8dd3ba0043b976be22f669fde7f87')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r673.gcbb2af0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

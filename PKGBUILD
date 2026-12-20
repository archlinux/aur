pkgname=opencode-git-bin
pkgver=2.6.6.r63.gb942028
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r63.gb942028-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r63.gb942028/opencode-git-2.6.6.r63.gb942028-1-x86_64.pkg.tar.zst")
sha256sums=('782d2056ea67d4fe139feab8c63a8ffa8dce939f4855d69bcb6db685859b5bc4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r63.gb942028-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

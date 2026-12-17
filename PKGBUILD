pkgname=opencode-git-bin
pkgver=2.6.3.r35.ge8dec7f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r35.ge8dec7f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r35.ge8dec7f/opencode-git-2.6.3.r35.ge8dec7f-1-x86_64.pkg.tar.zst")
sha256sums=('b5b52d71096b43f78a408c133eac81e8dffb8acd5c5c2bc2ae5a59bd3a81d564')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r35.ge8dec7f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

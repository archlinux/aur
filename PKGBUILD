pkgname=opencode-git-bin
pkgver=2.5.1.r5637.g8cd6860
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5637.g8cd6860-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5637.g8cd6860/opencode-git-2.5.1.r5637.g8cd6860-1-x86_64.pkg.tar.zst")
sha256sums=('74535dbba60fdabfd28ba863c23c01aea053f23f5f2f89c6196abcac88db89f3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5637.g8cd6860-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

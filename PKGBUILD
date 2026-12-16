pkgname=opencode-git-bin
pkgver=2.5.1.r5779.gda958d7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5779.gda958d7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5779.gda958d7/opencode-git-2.5.1.r5779.gda958d7-1-x86_64.pkg.tar.zst")
sha256sums=('0dd1a4f5398e4c6835ae05e074d5bc8c2d59a6fa0c9bf74e9ca8f84ce8d2ec78')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5779.gda958d7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.6.r449.g70558c1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r449.g70558c1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r449.g70558c1/opencode-git-2.6.6.r449.g70558c1-1-x86_64.pkg.tar.zst")
sha256sums=('41eccb1746e8288c296f50564261ca59fcf5eb683728df74ae71af2c5fbd0952')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r449.g70558c1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

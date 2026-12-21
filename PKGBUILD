pkgname=opencode-git-bin
pkgver=2.6.6.r485.g9e9a969
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r485.g9e9a969-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r485.g9e9a969/opencode-git-2.6.6.r485.g9e9a969-1-x86_64.pkg.tar.zst")
sha256sums=('64e11c5a5779c019a21fe644d0e662fbea7d4f4d25291b852f6b716b09c97a0c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r485.g9e9a969-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

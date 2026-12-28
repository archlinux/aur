pkgname=opencode-git-bin
pkgver=2.6.7.r612.gd50b96e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r612.gd50b96e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r612.gd50b96e/opencode-git-2.6.7.r612.gd50b96e-1-x86_64.pkg.tar.zst")
sha256sums=('efe9ff84b472eb23af352d0cc50588f419db137f2e5656f44f21729c91b8db8d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r612.gd50b96e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.5.1.r5587.g582d560
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5587.g582d560-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5587.g582d560/opencode-git-2.5.1.r5587.g582d560-1-x86_64.pkg.tar.zst")
sha256sums=('ccd2f61fcd9b5de61dd4e136c3b6732a364dd6463bd77926f90bf518d781b187')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5587.g582d560-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

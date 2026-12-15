pkgname=opencode-git-bin
pkgver=2.5.1.r5745.gbb97d8e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5745.gbb97d8e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5745.gbb97d8e/opencode-git-2.5.1.r5745.gbb97d8e-1-x86_64.pkg.tar.zst")
sha256sums=('50842e898e04da5ce65cea021b5255fe1e7d29db38f78c6f0b67af6887ffab8f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5745.gbb97d8e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

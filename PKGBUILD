pkgname=opencode-git-bin
pkgver=2.6.4.r444.gc3a0e3d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r444.gc3a0e3d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r444.gc3a0e3d/opencode-git-2.6.4.r444.gc3a0e3d-1-x86_64.pkg.tar.zst")
sha256sums=('38019a8b0219f625ec885878084294708bc072c3d608b9137402e264dfa3238c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r444.gc3a0e3d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

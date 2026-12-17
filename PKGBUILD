pkgname=opencode-git-bin
pkgver=2.5.1.r5975.gf31f18c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5975.gf31f18c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5975.gf31f18c/opencode-git-2.5.1.r5975.gf31f18c-1-x86_64.pkg.tar.zst")
sha256sums=('e26994162be7887d0120901d4cac57f2654bddd51c8dad081db173b345d9fa68')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5975.gf31f18c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

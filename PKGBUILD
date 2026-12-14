pkgname=opencode-git-bin
pkgver=2.5.1.r5473.gff800c7
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5473.gff800c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5473.gff800c7/opencode-git-2.5.1.r5473.gff800c7-1-x86_64.pkg.tar.zst")
sha256sums=('c47d608463d7d91b1709711296a01ca88f90c480fef6a6ca184ff5f8a811b72d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5473.gff800c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

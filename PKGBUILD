pkgname=opencode-git-bin
pkgver=2.5.1.r5967.ge5cea72
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5968.g59ce64e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5967.ge5cea72/opencode-git-2.5.1.r5968.g59ce64e-1-x86_64.pkg.tar.zst")
sha256sums=('2d881b820ad4a5131bf7a1986d903caea51f77ec380b9a1d87f680410b7cf50c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5968.g59ce64e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

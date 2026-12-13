pkgname=opencode-git-bin
pkgver=2.5.1.r5409.gcc58422
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5409.gcc58422-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5409.gcc58422/opencode-git-2.5.1.r5409.gcc58422-1-x86_64.pkg.tar.zst")
sha256sums=('8eb69e149e8a5d4ae1a423659264c31edac05132020ca9fe434f9f78a03f21f3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5409.gcc58422-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

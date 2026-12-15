pkgname=opencode-git-bin
pkgver=2.5.1.r5671.g9898e5b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5671.g9898e5b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5671.g9898e5b/opencode-git-2.5.1.r5671.g9898e5b-1-x86_64.pkg.tar.zst")
sha256sums=('1406acf22fa45b73ac10f401d184bfdd52c9ebfc83e1691cf07c97cdc3854f21')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5671.g9898e5b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

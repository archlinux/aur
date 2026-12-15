pkgname=opencode-git-bin
pkgver=2.5.1.r5708.g7a2c18a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5708.g7a2c18a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5708.g7a2c18a/opencode-git-2.5.1.r5708.g7a2c18a-1-x86_64.pkg.tar.zst")
sha256sums=('0c1f725d7bc3da2364834778c641919fbf2b250f25fee420667c016fa253cfba')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5708.g7a2c18a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

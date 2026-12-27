pkgname=opencode-git-bin
pkgver=2.6.7.r513.g57e1f9a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r513.g57e1f9a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r513.g57e1f9a/opencode-git-2.6.7.r513.g57e1f9a-1-x86_64.pkg.tar.zst")
sha256sums=('4d0fe1047cc90141709a15395c946590890004f607c66ac86a231d3fe02fc7a6')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r513.g57e1f9a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

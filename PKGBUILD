pkgname=opencode-git-bin
pkgver=2.6.4.r288.gea61326
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r288.gea61326-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r288.gea61326/opencode-git-2.6.4.r288.gea61326-1-x86_64.pkg.tar.zst")
sha256sums=('76daff171eeaccce4c4dcbf5a3da1d71d6e15c7dd20742bfa3c8d50a51d0bebd')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r288.gea61326-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

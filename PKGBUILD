pkgname=opencode-git-bin
pkgver=2.6.4.r446.g787d2ec
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r446.g787d2ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r446.g787d2ec/opencode-git-2.6.4.r446.g787d2ec-1-x86_64.pkg.tar.zst")
sha256sums=('2a1363c3ebb2ec8b4d44bc1995d8ae8e7e140270208a4c73749204495a08949c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r446.g787d2ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

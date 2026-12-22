pkgname=opencode-git-bin
pkgver=2.6.7.r78.gd71d33b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r78.gd71d33b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r78.gd71d33b/opencode-git-2.6.7.r78.gd71d33b-1-x86_64.pkg.tar.zst")
sha256sums=('dba7f62afbfac77de11347a3753a29b557558ea106624fa4120d4fa15e2ad635')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r78.gd71d33b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

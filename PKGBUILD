pkgname=opencode-git-bin
pkgver=2.6.7.r636.gd7366ba
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r636.gd7366ba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r636.gd7366ba/opencode-git-2.6.7.r636.gd7366ba-1-x86_64.pkg.tar.zst")
sha256sums=('e24f6cfb6c93167b982925b8b229a5b85ad348ecaf4d6eba2d0dcf261a5a4cee')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r636.gd7366ba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

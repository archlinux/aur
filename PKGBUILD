pkgname=opencode-git-bin
pkgver=2.6.6.r279.gd163457
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r279.gd163457-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r279.gd163457/opencode-git-2.6.6.r279.gd163457-1-x86_64.pkg.tar.zst")
sha256sums=('a323eab0b47d5e5d57327a6f7cfff626fcc3a68561d5b5f80660250f9e1c0991')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r279.gd163457-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

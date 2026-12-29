pkgname=opencode-git-bin
pkgver=2.7.0.r21.g42619c8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r21.g42619c8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r21.g42619c8/opencode-git-2.7.0.r21.g42619c8-1-x86_64.pkg.tar.zst")
sha256sums=('f4b2bec08eaaaef94c4fa8d57f5be351373184e5448e3c3a74316d6c571f2f1e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r21.g42619c8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

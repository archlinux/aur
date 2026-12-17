pkgname=opencode-git-bin
pkgver=2.5.1.r5932.g211e903
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5933.g56c8839-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5932.g211e903/opencode-git-2.5.1.r5933.g56c8839-1-x86_64.pkg.tar.zst")
sha256sums=('caf56e676bdd9cd99eef6a100a20e3d6aac13508a36b3abdc2871d90c2cc415f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5933.g56c8839-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

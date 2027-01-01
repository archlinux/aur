pkgname=opencode-git-bin
pkgver=2.7.0.r282.g08f1ce4
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r282.g08f1ce4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r282.g08f1ce4/opencode-git-2.7.0.r282.g08f1ce4-1-x86_64.pkg.tar.zst")
sha256sums=('2eb0306834f801059c69dabf76d41695c1aa0e28509d6bcaafcf3ebeba0771a7')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r282.g08f1ce4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

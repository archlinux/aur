pkgname=opencode-git-bin
pkgver=2.6.4.r438.g5e3f71e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r438.g5e3f71e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r438.g5e3f71e/opencode-git-2.6.4.r438.g5e3f71e-1-x86_64.pkg.tar.zst")
sha256sums=('febe1981579dd816d5307c7a62ce4db5a281c23a4592fca04f086a1a65e958e1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r438.g5e3f71e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

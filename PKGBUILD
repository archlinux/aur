pkgname=opencode-git-bin
pkgver=2.6.7.r639.gc0260f1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r639.gc0260f1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r639.gc0260f1/opencode-git-2.6.7.r639.gc0260f1-1-x86_64.pkg.tar.zst")
sha256sums=('a47556baafdff8b1b06a509fd892c6b6e3fc128e0efed272f612aa4ebd892059')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r639.gc0260f1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

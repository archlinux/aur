pkgname=opencode-git-bin
pkgver=2.6.3.r56.g2f1cf7d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r58.g5fa007d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r56.g2f1cf7d/opencode-git-2.6.3.r58.g5fa007d-1-x86_64.pkg.tar.zst")
sha256sums=('59a46b0a7cb6e56112f4408c8f636a52960280f58b7a11f3d960e1c5d9852361')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r58.g5fa007d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

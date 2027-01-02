pkgname=opencode-git-bin
pkgver=2.7.0.r346.ga30004d
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r346.ga30004d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r346.ga30004d/opencode-git-2.7.0.r346.ga30004d-1-x86_64.pkg.tar.zst")
sha256sums=('82c324bb64d7a7a4773a3cb4ed8abc2a6ce9325b17cd10bcdd6e0feb1a252bec')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r346.ga30004d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

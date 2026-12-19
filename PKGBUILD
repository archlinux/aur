pkgname=opencode-git-bin
pkgver=2.6.4.r296.gc7d6f45
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r296.gc7d6f45-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r296.gc7d6f45/opencode-git-2.6.4.r296.gc7d6f45-1-x86_64.pkg.tar.zst")
sha256sums=('e564fbdade7a485ae629ee5bd481d2df45b6f878dae7c58a07bfb72c76bf81fa')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r296.gc7d6f45-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.4.r431.gcae0f32
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r431.gcae0f32-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r431.gcae0f32/opencode-git-2.6.4.r431.gcae0f32-1-x86_64.pkg.tar.zst")
sha256sums=('2d4601dc1d93477abfeb28619c864af29318c25fe3c480b4a712f6eae5b6b8e4')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r431.gcae0f32-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

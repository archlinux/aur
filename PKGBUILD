pkgname=opencode-git-bin
pkgver=2.5.1.r5602.g0a611e9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5603.g223b685-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5602.g0a611e9/opencode-git-2.5.1.r5603.g223b685-1-x86_64.pkg.tar.zst")
sha256sums=('4da1fd8320f16804dd76da473e1f9365d9853b057b85be121fdc59236a2b4cdc')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5603.g223b685-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

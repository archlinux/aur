pkgname=opencode-git-bin
pkgver=2.6.7.r329.gf75967e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r329.gf75967e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r329.gf75967e/opencode-git-2.6.7.r329.gf75967e-1-x86_64.pkg.tar.zst")
sha256sums=('1cbe42eb29bff5110f88ad52a40596427ddf389707027bfc5487a441e90fa355')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r329.gf75967e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

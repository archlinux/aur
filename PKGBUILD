pkgname=opencode-git-bin
pkgver=2.7.0.r179.gbec040a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r179.gbec040a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r179.gbec040a/opencode-git-2.7.0.r179.gbec040a-1-x86_64.pkg.tar.zst")
sha256sums=('5ba1121538352097fea474465b2fbf42f2965d723c4e2ddf77aacad598fdc55a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r179.gbec040a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

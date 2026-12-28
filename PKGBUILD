pkgname=opencode-git-bin
pkgver=2.6.7.r613.g3c099fe
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r613.g3c099fe-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r613.g3c099fe/opencode-git-2.6.7.r613.g3c099fe-1-x86_64.pkg.tar.zst")
sha256sums=('3c961ea249cc2a20674966ef476e634196449dafebddabf4d93e9544f1d47d5d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r613.g3c099fe-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

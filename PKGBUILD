pkgname=opencode-git-bin
pkgver=2.6.7.r303.g3b5005f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r303.g3b5005f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r303.g3b5005f/opencode-git-2.6.7.r303.g3b5005f-1-x86_64.pkg.tar.zst")
sha256sums=('e351e61d775f57d4147e573bf2b13ecb2255158dfb585457823bc79fa5e4b251')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r303.g3b5005f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

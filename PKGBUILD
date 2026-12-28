pkgname=opencode-git-bin
pkgver=2.6.7.r635.gfb19bf9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r635.gfb19bf9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r635.gfb19bf9/opencode-git-2.6.7.r635.gfb19bf9-1-x86_64.pkg.tar.zst")
sha256sums=('dc101f7f8324d7f57bb85dd859108ecfe73a8db6896bcfa813fa2bc0c4b79f69')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r635.gfb19bf9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

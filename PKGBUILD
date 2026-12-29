pkgname=opencode-git-bin
pkgver=2.6.7.r674.gd9c98b1
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r674.gd9c98b1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r674.gd9c98b1/opencode-git-2.6.7.r674.gd9c98b1-1-x86_64.pkg.tar.zst")
sha256sums=('0dc21029243da4f5d4390882478c37054612ea73924954ccc7a8c708d06bfa3f')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r674.gd9c98b1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

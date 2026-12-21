pkgname=opencode-git-bin
pkgver=2.6.6.r535.gee445e0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r535.gee445e0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r535.gee445e0/opencode-git-2.6.6.r535.gee445e0-1-x86_64.pkg.tar.zst")
sha256sums=('9faffab4bb32768f0e50128cc456f16eeb21470bbb689f4f0c1221bb4f63325a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r535.gee445e0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

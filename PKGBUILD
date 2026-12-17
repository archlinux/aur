pkgname=opencode-git-bin
pkgver=2.5.1.r5954.ga85cfc8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5955.gc21cf81-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5954.ga85cfc8/opencode-git-2.5.1.r5955.gc21cf81-1-x86_64.pkg.tar.zst")
sha256sums=('05b8a8af168344c92ed99ad6fb0d1721fc83694a110db1a0b92dbedd82b38c69')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5955.gc21cf81-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

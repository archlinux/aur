pkgname=opencode-git-bin
pkgver=2.5.1.r5951.g611984b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5951.g611984b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5951.g611984b/opencode-git-2.5.1.r5951.g611984b-1-x86_64.pkg.tar.zst")
sha256sums=('1d50ae9bf8c3fd4f0f8b0bc7759ed4240364a340682387b801cac5ee0d8883e1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5951.g611984b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

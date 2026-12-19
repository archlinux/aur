pkgname=opencode-git-bin
pkgver=2.6.4.r417.gf8f083c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r417.gf8f083c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r417.gf8f083c/opencode-git-2.6.4.r417.gf8f083c-1-x86_64.pkg.tar.zst")
sha256sums=('28dbaf5fae643e4adbbb66c534b8feb27ac1ea60f6c0b9044fa2e4f117027601')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r417.gf8f083c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

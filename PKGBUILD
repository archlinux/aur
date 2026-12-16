pkgname=opencode-git-bin
pkgver=2.5.1.r5812.g36623c5
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5812.g36623c5-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5812.g36623c5/opencode-git-2.5.1.r5812.g36623c5-1-x86_64.pkg.tar.zst")
sha256sums=('8c83f61126d73afe01e6ba550bac9479631e1d044b40ba0da65376c0a52f7f54')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5812.g36623c5-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

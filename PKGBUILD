pkgname=opencode-git-bin
pkgver=2.5.1.r5515.g7acda4b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5516.gacd74fa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5515.g7acda4b/opencode-git-2.5.1.r5516.gacd74fa-1-x86_64.pkg.tar.zst")
sha256sums=('8e74b5c65b17ee9e54802f31069f4c91454c4f925089e9215775590cbf141a30')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5516.gacd74fa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

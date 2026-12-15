pkgname=opencode-git-bin
pkgver=2.5.1.r5596.g7b216bc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5596.g7b216bc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5596.g7b216bc/opencode-git-2.5.1.r5596.g7b216bc-1-x86_64.pkg.tar.zst")
sha256sums=('c1f505cbbb996c5a6f108d995eac30ea5b741ffa840d7f5c374147441c682c9d')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5596.g7b216bc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.7.r233.gd600b7b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r233.gd600b7b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r233.gd600b7b/opencode-git-2.6.7.r233.gd600b7b-1-x86_64.pkg.tar.zst")
sha256sums=('6c00100959ec89eb9e8a6a19efad06a5963fac0f20fd7954415af4fed1eb02a1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r233.gd600b7b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

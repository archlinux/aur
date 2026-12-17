pkgname=opencode-git-bin
pkgver=2.6.1.r51.g7feb7e2
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.1.r52.g722ac22-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.1.r51.g7feb7e2/opencode-git-2.6.1.r52.g722ac22-1-x86_64.pkg.tar.zst")
sha256sums=('a39a656c7a170b517757585f710e63b0b7be9573131fca45d2f6065fd5b8ed3a')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.1.r52.g722ac22-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

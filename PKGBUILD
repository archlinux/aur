pkgname=opencode-git-bin
pkgver=2.6.7.r148.g8076fa9
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r148.g8076fa9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r148.g8076fa9/opencode-git-2.6.7.r148.g8076fa9-1-x86_64.pkg.tar.zst")
sha256sums=('715312b7732da59c04e33cf954a38e4de22405dba17a8d09724dbb9fb330733b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r148.g8076fa9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

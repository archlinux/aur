pkgname=opencode-git-bin
pkgver=2.6.7.r245.g60479f0
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r245.g60479f0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r245.g60479f0/opencode-git-2.6.7.r245.g60479f0-1-x86_64.pkg.tar.zst")
sha256sums=('9f071f11b858747992cdfcf07cc164111c06e27bbf6b4e023c2df790802366fe')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r245.g60479f0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

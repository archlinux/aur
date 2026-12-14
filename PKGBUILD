pkgname=opencode-git-bin
pkgver=2.5.1.r5456.g830bb74
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5456.g830bb74-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5456.g830bb74/opencode-git-2.5.1.r5456.g830bb74-1-x86_64.pkg.tar.zst")
sha256sums=('ab55f682f6feb43a93c270a5625c1beac676f035bbc82bee424152f8e3dec873')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5456.g830bb74-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

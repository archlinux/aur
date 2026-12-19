pkgname=opencode-git-bin
pkgver=2.6.4.r416.gac31884
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r416.gac31884-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r416.gac31884/opencode-git-2.6.4.r416.gac31884-1-x86_64.pkg.tar.zst")
sha256sums=('c594be6e75447f733a1514954a0036a860fb920b675ce536db01dbb3e675a099')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r416.gac31884-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

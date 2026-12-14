pkgname=opencode-git-bin
pkgver=2.5.1.r5575.g99632c6
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5575.g99632c6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5575.g99632c6/opencode-git-2.5.1.r5575.g99632c6-1-x86_64.pkg.tar.zst")
sha256sums=('8857347edd23820f2cc816ebca5cbefd6377fa1c6eaeaddab30cce440ef7cfe3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5575.g99632c6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

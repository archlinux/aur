pkgname=opencode-git-bin
pkgver=2.6.4.r432.g398c960
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r432.g398c960-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r432.g398c960/opencode-git-2.6.4.r432.g398c960-1-x86_64.pkg.tar.zst")
sha256sums=('02b4ae11081878c0f5f6c56e6fc82270003fe3db5df04c1052cb6829bfdb357e')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r432.g398c960-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

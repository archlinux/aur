pkgname=opencode-git-bin
pkgver=2.6.3.r249.g66e99aa
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r249.g66e99aa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r249.g66e99aa/opencode-git-2.6.3.r249.g66e99aa-1-x86_64.pkg.tar.zst")
sha256sums=('968d6592c7abe35bb00de1faa8d1880587188a93d8ea8ee9003475315a322beb')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r249.g66e99aa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

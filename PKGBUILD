pkgname=opencode-git-bin
pkgver=2.6.7.r237.g0c3831e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r237.g0c3831e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r237.g0c3831e/opencode-git-2.6.7.r237.g0c3831e-1-x86_64.pkg.tar.zst")
sha256sums=('6548987445a384ea39e48c939931f245644bdb6c0fd41b86e34a00dbd854448c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r237.g0c3831e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.6.r120.g0c80eff
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r120.g0c80eff-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r120.g0c80eff/opencode-git-2.6.6.r120.g0c80eff-1-x86_64.pkg.tar.zst")
sha256sums=('bc9dfc497f28d9b38190e64f961d7fa98b331437e7a9b1f478e9a39aa9f65a50')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r120.g0c80eff-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

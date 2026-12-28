pkgname=opencode-git-bin
pkgver=2.6.7.r585.g3b6786f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r585.g3b6786f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r585.g3b6786f/opencode-git-2.6.7.r585.g3b6786f-1-x86_64.pkg.tar.zst")
sha256sums=('7b57b091907a949a174cf7e1b130bca35b8392ce169f2738f3094cdf5417b653')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r585.g3b6786f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

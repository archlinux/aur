pkgname=opencode-git-bin
pkgver=2.6.4.r447.g19eb52e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r447.g19eb52e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r447.g19eb52e/opencode-git-2.6.4.r447.g19eb52e-1-x86_64.pkg.tar.zst")
sha256sums=('d0a4fb1f480363eca81e421d72f849c214503670ff1e13991f71d462e8bab686')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r447.g19eb52e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

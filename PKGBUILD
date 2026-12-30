pkgname=opencode-git-bin
pkgver=2.7.0.r93.g78a551c
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r93.g78a551c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r93.g78a551c/opencode-git-2.7.0.r93.g78a551c-1-x86_64.pkg.tar.zst")
sha256sums=('b18b97aa8b0030b8a2be5e239853803b39b1e9523a452dc0ab9181b965426ed1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r93.g78a551c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

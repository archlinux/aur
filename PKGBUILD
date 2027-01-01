pkgname=opencode-git-bin
pkgver=2.7.0.r274.g192bcd8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r274.g192bcd8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r274.g192bcd8/opencode-git-2.7.0.r274.g192bcd8-1-x86_64.pkg.tar.zst")
sha256sums=('332ae1f91af62815222b4f06b470b59eacde679c7580d37037ae262407290016')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r274.g192bcd8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.7.0.r358.g4aee066
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r358.g4aee066-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r358.g4aee066/opencode-git-2.7.0.r358.g4aee066-1-x86_64.pkg.tar.zst")
sha256sums=('c7fb3617579948c7c7fd3bbf551fc389584ec584c533141ec8d2fabb70155953')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r358.g4aee066-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

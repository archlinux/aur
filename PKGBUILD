pkgname=opencode-git-bin
pkgver=2.6.7.r391.g371df75
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r391.g371df75-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r391.g371df75/opencode-git-2.6.7.r391.g371df75-1-x86_64.pkg.tar.zst")
sha256sums=('7cb435c012a699f1039799814f36cbe19c991f58961f3688aee492a7744ec238')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r391.g371df75-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.0.r41.gdacbfbc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.0.r41.gdacbfbc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.0.r41.gdacbfbc/opencode-git-2.6.0.r41.gdacbfbc-1-x86_64.pkg.tar.zst")
sha256sums=('1041d2b6ccfe0377905a32fff40b7f91840f93a1d942d02af59a962fc490bb4b')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.0.r41.gdacbfbc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

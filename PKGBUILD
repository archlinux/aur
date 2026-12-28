pkgname=opencode-git-bin
pkgver=2.6.7.r587.g657986a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r587.g657986a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r587.g657986a/opencode-git-2.6.7.r587.g657986a-1-x86_64.pkg.tar.zst")
sha256sums=('28bfa95bacd8e6f7d7f678311eb7b67ff2b07679ba49f8a8ab1bc9f541f6e5b9')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r587.g657986a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

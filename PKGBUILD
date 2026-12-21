pkgname=opencode-git-bin
pkgver=2.6.6.r462.gc6c4c4a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r462.gc6c4c4a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r462.gc6c4c4a/opencode-git-2.6.6.r462.gc6c4c4a-1-x86_64.pkg.tar.zst")
sha256sums=('f1b1592bff0fc3fcc7d7c598a1d04e22b370af962a0bdbe99185bb39c8dbfa60')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r462.gc6c4c4a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

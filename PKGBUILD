pkgname=opencode-git-bin
pkgver=2.6.7.r593.g084e678
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r593.g084e678-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r593.g084e678/opencode-git-2.6.7.r593.g084e678-1-x86_64.pkg.tar.zst")
sha256sums=('908862dba4054917c29557a55c49d9ef61c3434c1f2387a45715438380b36eec')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r593.g084e678-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

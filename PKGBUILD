pkgname=opencode-git-bin
pkgver=2.6.7.r325.gaef4b2b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r325.gaef4b2b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r325.gaef4b2b/opencode-git-2.6.7.r325.gaef4b2b-1-x86_64.pkg.tar.zst")
sha256sums=('c8f657bd9979608b4185d2a85d9e29ed4557e34d9256f423eec27db5e002a5b5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r325.gaef4b2b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

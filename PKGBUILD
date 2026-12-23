pkgname=opencode-git-bin
pkgver=2.6.7.r313.g77c8cdd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r313.g77c8cdd-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r313.g77c8cdd/opencode-git-2.6.7.r313.g77c8cdd-1-x86_64.pkg.tar.zst")
sha256sums=('09b77e171176f4a1ae21b522ba38f69e7d2befc058ce938c1f1519b02e1f2161')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r313.g77c8cdd-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.5.1.r5770.g1aa659b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5771.ga35f0dc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5770.g1aa659b/opencode-git-2.5.1.r5771.ga35f0dc-1-x86_64.pkg.tar.zst")
sha256sums=('addaa981cce05963e761e1c3313bffbacf5fb050b78d7d1527ca863b0d0375ea')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5771.ga35f0dc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.6.7.r591.gaca4c18
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r591.gaca4c18-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r591.gaca4c18/opencode-git-2.6.7.r591.gaca4c18-1-x86_64.pkg.tar.zst")
sha256sums=('e28f07aa93538e27f84d0b06870e760f864a7769aad56b2a2914218e1e29ab5c')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r591.gaca4c18-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

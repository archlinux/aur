pkgname=opencode-git-bin
pkgver=2.6.7.r94.ga05266a
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r94.ga05266a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r94.ga05266a/opencode-git-2.6.7.r94.ga05266a-1-x86_64.pkg.tar.zst")
sha256sums=('ba1f46a8ee144f061a969db2557d7d9870ca1dfa5a926636fdcbaff112726290')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r94.ga05266a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

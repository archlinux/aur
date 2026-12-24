pkgname=opencode-git-bin
pkgver=2.6.7.r344.g1df3dca
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r344.g1df3dca-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r344.g1df3dca/opencode-git-2.6.7.r344.g1df3dca-1-x86_64.pkg.tar.zst")
sha256sums=('8e05e4351462b25d9e24db4c18e30c4d119ecb9e2e8ae1973691d914cfcfc194')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r344.g1df3dca-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

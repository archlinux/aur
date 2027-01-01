pkgname=opencode-git-bin
pkgver=2.7.0.r305.gef21470
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r305.gef21470-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r305.gef21470/opencode-git-2.7.0.r305.gef21470-1-x86_64.pkg.tar.zst")
sha256sums=('b17de524dbb82b1adcf3b28dac75e2ab0124a62c3444fcb8f226c898ef0a28cf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r305.gef21470-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

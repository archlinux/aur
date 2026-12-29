pkgname=opencode-git-bin
pkgver=2.7.0.r38.g32db84e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r38.g32db84e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r38.g32db84e/opencode-git-2.7.0.r38.g32db84e-1-x86_64.pkg.tar.zst")
sha256sums=('25a7532160a94bccd16604882b242d1dbbbeb6eea69cbc6913caf1d8a3192330')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r38.g32db84e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

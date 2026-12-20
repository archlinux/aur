pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6279.g030ec2f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6279.g030ec2f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6279.g030ec2f/opencode-desktop-git-2.6.6.dev.r6279.g030ec2f-1-x86_64.pkg.tar.zst")
sha256sums=('fbd9f50732ae49869acda21b45620b869c9b581dfc50b5d4770b81b75876c585')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6279.g030ec2f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

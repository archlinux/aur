pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7197.g736689f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7197.g736689f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7197.g736689f/opencode-desktop-git-2.7.0.dev.r7197.g736689f-1-x86_64.pkg.tar.zst")
sha256sums=('9a50f56441d3550b45229e8a47ec2bf17b9a87b4d4a49d543dd1328f8a366b8c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7197.g736689f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

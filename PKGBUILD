pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5007.g6eb263b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5007.g6eb263b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5007.g6eb263b/opencode-desktop-git-0.0.0.dev.r5007.g6eb263b-1-x86_64.pkg.tar.zst")
sha256sums=('b94d6003a2fa9c87bd00211c08bc8fa8a65dce114037865eaaa4b3d5a4449ff9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5007.g6eb263b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5418.g7281ece
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5419.g6349573-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5418.g7281ece/opencode-desktop-git-2.6.1.dev.r5419.g6349573-1-x86_64.pkg.tar.zst")
sha256sums=('9da219910a1de434f1f8a1348a62033ab0aca4a160d369dd2d92be5b7f5f1d6a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5419.g6349573-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

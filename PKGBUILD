pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5147.gdab3d24
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5148.gb476567-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5147.gdab3d24/opencode-desktop-git-0.0.0.dev.r5148.gb476567-1-x86_64.pkg.tar.zst")
sha256sums=('791d6d4021294eb764b5c8109c837c6bffc87365bab230b9c62623ade25dbaeb')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5148.gb476567-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5206.g55249ec
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5206.g55249ec-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5206.g55249ec/opencode-desktop-git-2.5.1.dev.r5206.g55249ec-1-x86_64.pkg.tar.zst")
sha256sums=('616e57774acef181894112f739c69a3e7de189d012c7c96ef0135f9e55573f4c')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5206.g55249ec-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6500.gf0a915e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6500.gf0a915e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6500.gf0a915e/opencode-desktop-git-2.6.6.dev.r6500.gf0a915e-1-x86_64.pkg.tar.zst")
sha256sums=('082cb919ceb5fcdec84b9792ff30244ad1e9cfd37af257a2fa30532d598e4adb')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6500.gf0a915e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

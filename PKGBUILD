pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5450.g8ab0a0b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5451.gc45c552-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5450.g8ab0a0b/opencode-desktop-git-2.6.1.dev.r5451.gc45c552-1-x86_64.pkg.tar.zst")
sha256sums=('6a8924dd0ec3090c37a416b6de1d2f2de509711dc6cd68ccdc49ce34722db6b3')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5451.gc45c552-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

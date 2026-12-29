pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7133.g4e5144d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7133.g4e5144d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7133.g4e5144d/opencode-desktop-git-2.7.0.dev.r7133.g4e5144d-1-x86_64.pkg.tar.zst")
sha256sums=('af1aaaf3fb07c37103d0d277f98dbe68878eea7a78f782132a6329394c24e4bc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7133.g4e5144d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

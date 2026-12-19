pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6046.g218e614
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6046.g218e614-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6046.g218e614/opencode-desktop-git-2.6.4.dev.r6046.g218e614-1-x86_64.pkg.tar.zst")
sha256sums=('e9ad451b8fe8430262a5d9aec0451b461a0344e159dfe5a8e4d5d16a198d69fa')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6046.g218e614-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

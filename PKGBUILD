pkgname=opencode-desktop-git-bin
pkgver=2.6.5.dev.r6133.gb615f5c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.5.dev.r6133.gb615f5c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.5.dev.r6133.gb615f5c/opencode-desktop-git-2.6.5.dev.r6133.gb615f5c-1-x86_64.pkg.tar.zst")
sha256sums=('19c7945175a63acbb245ed9e8c9b34038e32fdbac2ca6856f9537766dc25782f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.5.dev.r6133.gb615f5c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

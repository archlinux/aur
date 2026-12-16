pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5254.g839093d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5254.g839093d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5254.g839093d/opencode-desktop-git-2.5.1.dev.r5254.g839093d-1-x86_64.pkg.tar.zst")
sha256sums=('bf9eaf657863d5d6148096ffa0f8503f2f2bfbc8f158d9a3a2e2376ae04b6c26')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5254.g839093d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

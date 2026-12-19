pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6003.g40b54f4
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6003.g40b54f4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6003.g40b54f4/opencode-desktop-git-2.6.4.dev.r6003.g40b54f4-1-x86_64.pkg.tar.zst")
sha256sums=('1f70d3f4a4d6c31fb8cf6708ba1b5aadebd88f9e7d492d502152e9a6e01e78d9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6003.g40b54f4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

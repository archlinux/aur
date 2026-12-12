pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4807.g03c4274
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4807.g03c4274-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4807.g03c4274/opencode-rune-git-0.0.0.dev.r4807.g03c4274-1-x86_64.pkg.tar.zst")
sha256sums=('a783a443f6278a4d04f6c36bb90770d71ffdb99f2d3010d9f76ad582bcdbc227')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4807.g03c4274-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

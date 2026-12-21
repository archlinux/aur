pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6634.gf3348d7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6634.gf3348d7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6634.gf3348d7/opencode-desktop-git-2.6.6.dev.r6634.gf3348d7-1-x86_64.pkg.tar.zst")
sha256sums=('31420a26412b6c4649f37724bb8f67744d624f20c33089d3f6118233d48f0bf9')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6634.gf3348d7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

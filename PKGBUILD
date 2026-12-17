pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5446.gb855f67
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5446.gb855f67-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5446.gb855f67/opencode-desktop-git-2.6.1.dev.r5446.gb855f67-1-x86_64.pkg.tar.zst")
sha256sums=('df858edca329fc18c9289a84b02fd8d04c5b94810fc55bc4231d4814a5cf2506')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5446.gb855f67-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

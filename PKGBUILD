pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6494.gdb1d8bb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6494.gdb1d8bb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6494.gdb1d8bb/opencode-desktop-git-2.6.6.dev.r6494.gdb1d8bb-1-x86_64.pkg.tar.zst")
sha256sums=('1a8a46dee85f6ff1f07d32702d2cee84836101ed541dc0d1d8dba50376a98060')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6494.gdb1d8bb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

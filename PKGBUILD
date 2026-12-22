pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6979.gdcf94a4
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6979.gdcf94a4-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6979.gdcf94a4/opencode-desktop-git-2.6.7.dev.r6979.gdcf94a4-1-x86_64.pkg.tar.zst")
sha256sums=('7d1c8e634436ed22911db6d2d5395a16f8106be283bf12fee703d93a5104336d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6979.gdcf94a4-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

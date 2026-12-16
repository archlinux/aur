pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5288.g1af0071
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5291.gfe04457-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5288.g1af0071/opencode-desktop-git-2.5.1.dev.r5291.gfe04457-1-x86_64.pkg.tar.zst")
sha256sums=('ca89dc33e8aaaf35ea9182ab8ef5f6063213a2cef388d1c68302787588f3a7a4')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5291.gfe04457-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

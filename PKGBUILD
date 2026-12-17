pkgname=opencode-desktop-git-bin
pkgver=2.6.1.dev.r5442.ga5134b7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.1.dev.r5442.ga5134b7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.1.dev.r5442.ga5134b7/opencode-desktop-git-2.6.1.dev.r5442.ga5134b7-1-x86_64.pkg.tar.zst")
sha256sums=('058ec081dba488c62efcbf683bcd00f7c4b91ac5114a120eb0da1075632e3586')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.1.dev.r5442.ga5134b7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

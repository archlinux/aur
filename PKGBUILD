pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7177.g0898f2b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7177.g0898f2b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7177.g0898f2b/opencode-desktop-git-2.7.0.dev.r7177.g0898f2b-1-x86_64.pkg.tar.zst")
sha256sums=('0fe48247962a255fc023f7fa868d4b732067339d943a4333bea22b5b1c6726d8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7177.g0898f2b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

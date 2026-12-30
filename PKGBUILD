pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7161.g4edbedb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7161.g4edbedb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7161.g4edbedb/opencode-desktop-git-2.7.0.dev.r7161.g4edbedb-1-x86_64.pkg.tar.zst")
sha256sums=('395c3719359ccb8964ab655c3a1377a996b4d38e4fa43245c30d99f6776dadec')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7161.g4edbedb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

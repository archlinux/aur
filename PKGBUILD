pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6454.gb7df667
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6454.gb7df667-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6454.gb7df667/opencode-desktop-git-2.6.6.dev.r6454.gb7df667-1-x86_64.pkg.tar.zst")
sha256sums=('9d8d43e99a4b80e7634e349bbe0784afde2aebb2ee3f7f5b0c8b918b0cf00c1a')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6454.gb7df667-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

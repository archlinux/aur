pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6853.g4c676a6
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6853.g4c676a6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6853.g4c676a6/opencode-desktop-git-2.6.7.dev.r6853.g4c676a6-1-x86_64.pkg.tar.zst")
sha256sums=('b9d6d648b9b6f68d4f8569f9541af3915f76f085bdfbcf645b7c42581cfdbdf7')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6853.g4c676a6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

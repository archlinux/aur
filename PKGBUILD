pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r6096.g20461df
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r6096.g20461df-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r6096.g20461df/opencode-desktop-git-2.6.4.dev.r6096.g20461df-1-x86_64.pkg.tar.zst")
sha256sums=('10cd701a326649e68c3c33645b0394d36de77df2974a23e47b4b535ff2ae22bc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r6096.g20461df-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

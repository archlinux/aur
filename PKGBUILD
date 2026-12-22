pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6868.ge870651
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6868.ge870651-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6868.ge870651/opencode-desktop-git-2.6.7.dev.r6868.ge870651-1-x86_64.pkg.tar.zst")
sha256sums=('391c97b0d4453a81b10db895070f103acd5a3a17a910631b17e26ca479ccf3f8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6868.ge870651-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

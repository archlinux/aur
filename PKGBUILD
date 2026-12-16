pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5214.g4370435
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5215.gcbc69dc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5214.g4370435/opencode-desktop-git-2.5.1.dev.r5215.gcbc69dc-1-x86_64.pkg.tar.zst")
sha256sums=('eaa9071942f64507affa4ba61c5bc578ab31c79aa47db3ae8bbb5104d5e5dda1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5215.gcbc69dc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5017.g91a81cb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5018.gcdede1e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5017.g91a81cb/opencode-desktop-git-0.0.0.dev.r5018.gcdede1e-1-x86_64.pkg.tar.zst")
sha256sums=('ed0d724a986b163cc3576150414811df02f4b3b3d46d0de08f40e0e8e4aa8036')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5018.gcdede1e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

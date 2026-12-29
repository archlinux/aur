pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7139.gf58b130
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7139.gf58b130-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7139.gf58b130/opencode-desktop-git-2.7.0.dev.r7139.gf58b130-1-x86_64.pkg.tar.zst")
sha256sums=('77c0250c300fd143c373ac7cda296b917dde4717c89a70c5a2117aa692ce4980')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7139.gf58b130-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

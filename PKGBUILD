pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6296.ga1e4109
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6296.ga1e4109-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6296.ga1e4109/opencode-desktop-git-2.6.6.dev.r6296.ga1e4109-1-x86_64.pkg.tar.zst")
sha256sums=('2541291590e26ea86338f18cd678737b010a6b25d2cc6c9ca88e722bd771b4ee')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6296.ga1e4109-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

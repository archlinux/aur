pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5800.gf7f4034
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5800.gf7f4034-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5800.gf7f4034/opencode-desktop-git-2.6.4.dev.r5800.gf7f4034-1-x86_64.pkg.tar.zst")
sha256sums=('03fd320f1e4dce53c08d623340f69b07ba3ef27824801c19bc9625530943e25b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5800.gf7f4034-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4996.geadc3b9
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4996.geadc3b9-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4996.geadc3b9/opencode-desktop-git-0.0.0.dev.r4996.geadc3b9-1-x86_64.pkg.tar.zst")
sha256sums=('5afb0adb633c36db9ee6d2d5a5091c6f79eb34925f9a1e11dbcac71fa459e7b0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4996.geadc3b9-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

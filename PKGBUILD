pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6804.g1d6303e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6804.g1d6303e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6804.g1d6303e/opencode-desktop-git-2.6.6.dev.r6804.g1d6303e-1-x86_64.pkg.tar.zst")
sha256sums=('b979e8c1d0044f9659df13b935ff66e57542676c3fd65e92fdb5f00c076c7ac1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6804.g1d6303e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

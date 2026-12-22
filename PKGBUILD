pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6840.g19515c7
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6840.g19515c7-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6840.g19515c7/opencode-desktop-git-2.6.7.dev.r6840.g19515c7-1-x86_64.pkg.tar.zst")
sha256sums=('f36e36b411354c31fbb0eb7f24f9bc0983a4e20e60d410caa28dfb38ce8224e0')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6840.g19515c7-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

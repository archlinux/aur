pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5678.g071b69e
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5678.g071b69e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5678.g071b69e/opencode-desktop-git-2.6.3.dev.r5678.g071b69e-1-x86_64.pkg.tar.zst")
sha256sums=('131937ea7a5b68a82de3dca474cd8428131c7900781d08620c629e3529cb9f6d')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5678.g071b69e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

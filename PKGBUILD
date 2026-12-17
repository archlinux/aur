pkgname=opencode-desktop-git-bin
pkgver=2.6.0.dev.r5391.gd80108a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.0.dev.r5392.ge4f8aba-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.0.dev.r5391.gd80108a/opencode-desktop-git-2.6.0.dev.r5392.ge4f8aba-1-x86_64.pkg.tar.zst")
sha256sums=('2cda798b4f5ce15af8226ca62eb0a3c7b1888e7cb68496377da1033a4d8ad5c2')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.0.dev.r5392.ge4f8aba-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=2.6.3.dev.r5504.g13f350c
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.3.dev.r5505.g66ac5c8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.3.dev.r5504.g13f350c/opencode-desktop-git-2.6.3.dev.r5505.g66ac5c8-1-x86_64.pkg.tar.zst")
sha256sums=('7eaed30630c31a3e7c2baa91595583cda4507da1b8ab25221708dee670b8b196')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.3.dev.r5505.g66ac5c8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

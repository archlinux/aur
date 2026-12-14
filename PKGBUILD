pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5035.ge0c2f5b
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5035.ge0c2f5b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5035.ge0c2f5b/opencode-desktop-git-0.0.0.dev.r5035.ge0c2f5b-1-x86_64.pkg.tar.zst")
sha256sums=('79e829080d55a08aaffe1a6c16d9797c984a1bc99b8e36040e3bb986a723e1b1')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5035.ge0c2f5b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

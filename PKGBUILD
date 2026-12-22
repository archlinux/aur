pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6757.g0757bd1
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6757.g0757bd1-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6757.g0757bd1/opencode-desktop-git-2.6.6.dev.r6757.g0757bd1-1-x86_64.pkg.tar.zst")
sha256sums=('201f0f4afe2b38ebeddfdb7fedc54357bd7ee0cd5c39b10433701ba6edaf8b0b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6757.g0757bd1-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

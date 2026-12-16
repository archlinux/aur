pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5212.g87c461f
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5213.g26c10b0-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5212.g87c461f/opencode-desktop-git-2.5.1.dev.r5213.g26c10b0-1-x86_64.pkg.tar.zst")
sha256sums=('4f03d0506ccb2a2e205c990a21f3eef58dd6a2a1ca6064b7912ce1ffa4664990')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5213.g26c10b0-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

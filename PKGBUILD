pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7210.g8c8b669
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7210.g8c8b669-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7210.g8c8b669/opencode-desktop-git-2.7.0.dev.r7210.g8c8b669-1-x86_64.pkg.tar.zst")
sha256sums=('dd0dcb7d11a3b92367c98811269469c0f7b7d474a41f237520d4a4ab30c1f938')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7210.g8c8b669-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

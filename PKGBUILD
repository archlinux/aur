pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5158.ge2d0f93
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.0.0.dev.r5158.ge2d0f93-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5158.ge2d0f93/opencode-desktop-git-2.0.0.dev.r5158.ge2d0f93-1-x86_64.pkg.tar.zst")
sha256sums=('509d53ba6cfe5a4c74b6bac0decf8b476e61a11aef34cb03660420e6ef85e5cc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.0.0.dev.r5158.ge2d0f93-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

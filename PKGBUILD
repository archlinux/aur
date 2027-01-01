pkgname=opencode-desktop-git-bin
pkgver=2.7.0.dev.r7217.g8a16bee
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.7.0.dev.r7217.g8a16bee-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.7.0.dev.r7217.g8a16bee/opencode-desktop-git-2.7.0.dev.r7217.g8a16bee-1-x86_64.pkg.tar.zst")
sha256sums=('3f2ec2be672c031e1efc06e2f0e6bba33eb20a19de9952c067da683b7fcf3194')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.7.0.dev.r7217.g8a16bee-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

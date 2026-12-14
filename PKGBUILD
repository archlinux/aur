pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5076.g1ec2fce
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5076.g1ec2fce-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5076.g1ec2fce/opencode-desktop-git-0.0.0.dev.r5076.g1ec2fce-1-x86_64.pkg.tar.zst")
sha256sums=('f2bb785367dd904e13bfac9155528bb0e1e8c8630ec85d117cca79c015291a35')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5076.g1ec2fce-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

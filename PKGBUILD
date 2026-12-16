pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5199.g922c0da
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5199.g922c0da-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5199.g922c0da/opencode-desktop-git-2.5.1.dev.r5199.g922c0da-1-x86_64.pkg.tar.zst")
sha256sums=('8cc2cf697f3bbd68ec2d051512f975ba402348bc85efde872c14c6480b4391cc')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5199.g922c0da-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

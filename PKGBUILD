pkgname=opencode-desktop-git-bin
pkgver=2.5.1.dev.r5191.gedb8d03
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.5.1.dev.r5191.gedb8d03-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.5.1.dev.r5191.gedb8d03/opencode-desktop-git-2.5.1.dev.r5191.gedb8d03-1-x86_64.pkg.tar.zst")
sha256sums=('e3a5ceb44a3f159ad429c0b5d54d77c0934aabb7c539b2172263accc05ef7132')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.5.1.dev.r5191.gedb8d03-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

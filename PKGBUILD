pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5847.g0ac2f5d
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5847.g0ac2f5d-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5847.g0ac2f5d/opencode-desktop-git-2.6.4.dev.r5847.g0ac2f5d-1-x86_64.pkg.tar.zst")
sha256sums=('8e66f1b377452151d0c11edbc7f0034ea55beb8c1427b17d2c10b8ecc93675c8')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5847.g0ac2f5d-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

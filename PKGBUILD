pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r4972.g27c5682
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r4972.g27c5682-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r4972.g27c5682/opencode-desktop-git-0.0.0.dev.r4972.g27c5682-1-x86_64.pkg.tar.zst")
sha256sums=('3cf1f4ea351e384161645b1891f76a0fbfec5aa1871db723f0e7d4569e58a63f')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r4972.g27c5682-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=0.0.0.dev.r5104.g8fb52a2
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-0.0.0.dev.r5108.g7f8f9cb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-0.0.0.dev.r5104.g8fb52a2/opencode-desktop-git-0.0.0.dev.r5108.g7f8f9cb-1-x86_64.pkg.tar.zst")
sha256sums=('55a8ac4bd2e5b7900fceb9977e3fd8f4b12352a3e35fda3662d03049a05370ce')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-0.0.0.dev.r5108.g7f8f9cb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

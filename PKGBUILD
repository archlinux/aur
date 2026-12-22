pkgname=opencode-desktop-git-bin
pkgver=2.6.7.dev.r6926.gd49e7fa
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.7.dev.r6926.gd49e7fa-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.7.dev.r6926.gd49e7fa/opencode-desktop-git-2.6.7.dev.r6926.gd49e7fa-1-x86_64.pkg.tar.zst")
sha256sums=('e235af9277f591ab6f8cac096fd74e92acde76f0a6a4535843c080b09d7c5110')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.7.dev.r6926.gd49e7fa-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

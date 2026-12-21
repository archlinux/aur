pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6461.gb36100a
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6461.gb36100a-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6461.gb36100a/opencode-desktop-git-2.6.6.dev.r6461.gb36100a-1-x86_64.pkg.tar.zst")
sha256sums=('29ec8c85439e84a396e81debf99cbd7090210fdb8a48d9b8a07ff425b10d3187')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6461.gb36100a-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

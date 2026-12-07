pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3847.g8ac41ba
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3848.g17ac374-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3847.g8ac41ba/opencode-rune-git-0.0.0.dev.r3848.g17ac374-1-x86_64.pkg.tar.zst")
sha256sums=('03fcfccc78d73981f5b881e4258c22d1a84ae18766c4c253f7ce702575f00ea5')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3848.g17ac374-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

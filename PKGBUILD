pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4538.g51178eb
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4541.g35d2995-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4538.g51178eb/opencode-rune-git-0.0.0.dev.r4541.g35d2995-1-x86_64.pkg.tar.zst")
sha256sums=('3c1ea163bda8b95961ad8cc2598f28b3c6c980885ffc40bbcd356a99269a0990')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4541.g35d2995-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

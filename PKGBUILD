pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r3727.gd9dcda6
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r3727.gd9dcda6-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r3727.gd9dcda6/opencode-rune-git-0.0.0.dev.r3727.gd9dcda6-1-x86_64.pkg.tar.zst")
sha256sums=('db4f67978ad0de0c5385f99623720366b08115a5fbbef8e5cd9e256bda2f7054')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r3727.gd9dcda6-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4271.gee36e85
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4274.gdb51e77-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4271.gee36e85/opencode-rune-git-0.0.0.dev.r4274.gdb51e77-1-x86_64.pkg.tar.zst")
sha256sums=('42d694ac0c43c3e5fc658b30a05d0a60337956a424d30ae029109293564060c7')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4274.gdb51e77-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

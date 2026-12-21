pkgname=opencode-desktop-git-bin
pkgver=2.6.6.dev.r6616.g9e9a969
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.6.dev.r6616.g9e9a969-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.6.dev.r6616.g9e9a969/opencode-desktop-git-2.6.6.dev.r6616.g9e9a969-1-x86_64.pkg.tar.zst")
sha256sums=('b340ef4d77f89b7615a29d0df76ef55dc35cce04a0f0a233567fee59d429156b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.6.dev.r6616.g9e9a969-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

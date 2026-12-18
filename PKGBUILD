pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5727.gb52ad91
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5727.gb52ad91-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5727.gb52ad91/opencode-desktop-git-2.6.4.dev.r5727.gb52ad91-1-x86_64.pkg.tar.zst")
sha256sums=('56675dd0a434a363c95e0f4cd6b8802c1e687600df8fe6e98728f572bf277d0b')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5727.gb52ad91-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-desktop-git-bin
pkgver=2.6.4.dev.r5741.g830bbeb
pkgrel=1
pkgdesc='OpenCode desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-desktop'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-desktop' 'opencode-rune')
conflicts=('opencode-desktop' 'opencode-desktop-git' 'opencode-rune-git' 'opencode-rune-git-bin' 'opencode-rune-bin')
options=('!strip' '!debug')
source=("opencode-desktop-git-2.6.4.dev.r5741.g830bbeb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-desktop/releases/download/bin-2.6.4.dev.r5741.g830bbeb/opencode-desktop-git-2.6.4.dev.r5741.g830bbeb-1-x86_64.pkg.tar.zst")
sha256sums=('4347bc2bb59835cb14fbe72ee61f7f616c4e1c3206a4cdbd7383a0448c804e47')
package() {
  bsdtar -xf "$srcdir/opencode-desktop-git-2.6.4.dev.r5741.g830bbeb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

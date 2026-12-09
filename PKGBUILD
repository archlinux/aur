pkgname=opencode-rune-git-bin
pkgver=0.0.0.dev.r4147.gff9db8d
pkgrel=1
pkgdesc='OpenCode (Rune) desktop client (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-rune-git'
license=('MIT')
depends=('glibc' 'hicolor-icon-theme' 'libgcc' 'libxkbcommon' 'opencode')
provides=('opencode-rune')
conflicts=('opencode-rune-git')
options=('!strip' '!debug')
source=("opencode-rune-git-0.0.0.dev.r4148.ge38782c-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-rune-git/releases/download/bin-0.0.0.dev.r4147.gff9db8d/opencode-rune-git-0.0.0.dev.r4148.ge38782c-1-x86_64.pkg.tar.zst")
sha256sums=('86047870dbb64989d9a517453bf0994c1f6d2404492aa7f341a9e0c01f91cf65')
package() {
  bsdtar -xf "$srcdir/opencode-rune-git-0.0.0.dev.r4148.ge38782c-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

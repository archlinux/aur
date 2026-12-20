pkgname=opencode-git-bin
pkgver=2.6.6.r118.g9f398b8
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.6.r118.g9f398b8-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.6.r118.g9f398b8/opencode-git-2.6.6.r118.g9f398b8-1-x86_64.pkg.tar.zst")
sha256sums=('5c859271a18c29553e7c6fe41850804d77464bc1d2f198e9c2a1a02916eb26f5')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.6.r118.g9f398b8-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

pkgname=opencode-git-bin
pkgver=2.5.1.r5871.g6e383fb
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5871.g6e383fb-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5871.g6e383fb/opencode-git-2.5.1.r5871.g6e383fb-1-x86_64.pkg.tar.zst")
sha256sums=('d8f95f59fe5546d29277d8844ed482242c13d3d16171619626641823b45180a1')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5871.g6e383fb-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

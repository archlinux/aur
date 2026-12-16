pkgname=opencode-git-bin
pkgver=2.5.1.r5764.gedb8d03
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5764.gedb8d03-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5764.gedb8d03/opencode-git-2.5.1.r5764.gedb8d03-1-x86_64.pkg.tar.zst")
sha256sums=('4fa9ce8383b5491f35e3d9cab8cb0160586cdace8476d4956fd50969e37da361')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5764.gedb8d03-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

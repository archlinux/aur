pkgname=opencode-git-bin
pkgver=2.5.1.r5754.g4e97712
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5754.g4e97712-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5754.g4e97712/opencode-git-2.5.1.r5754.g4e97712-1-x86_64.pkg.tar.zst")
sha256sums=('9920c8aee5366c3d707452dc68166de9ccaee74813e40e1be3f08e3a19476cab')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5754.g4e97712-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

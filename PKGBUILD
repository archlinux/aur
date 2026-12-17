pkgname=opencode-git-bin
pkgver=2.6.3.r43.g018e712
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.3.r43.g018e712-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.3.r43.g018e712/opencode-git-2.6.3.r43.g018e712-1-x86_64.pkg.tar.zst")
sha256sums=('762fd1ccad9516c44e87fe59176a71ec202871edaea6a66511beb305170c11be')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.3.r43.g018e712-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

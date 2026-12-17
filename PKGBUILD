pkgname=opencode-git-bin
pkgver=2.5.1.r5920.g56869dd
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5921.g7a5ed55-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5920.g56869dd/opencode-git-2.5.1.r5921.g7a5ed55-1-x86_64.pkg.tar.zst")
sha256sums=('e31383c253f1730ac341a2f5bc8fe6f32e7a4232bd393eac69e264a761130e22')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5921.g7a5ed55-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

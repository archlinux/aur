pkgname=opencode-git-bin
pkgver=2.5.1.r5928.g0d8174b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5928.g0d8174b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5928.g0d8174b/opencode-git-2.5.1.r5928.g0d8174b-1-x86_64.pkg.tar.zst")
sha256sums=('b5287e9b5b42d71b1df723ea80fab15da000e4ec6204d2ec909ca3a5b46e4d26')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5928.g0d8174b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

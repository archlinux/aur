pkgname=opencode-git-bin
pkgver=2.7.0.r170.g94abdbc
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r170.g94abdbc-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r170.g94abdbc/opencode-git-2.7.0.r170.g94abdbc-1-x86_64.pkg.tar.zst")
sha256sums=('4f9605825fde5b3e1d292958abe1accb100c8c6fedfc3aedad9dbf81134d5869')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r170.g94abdbc-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

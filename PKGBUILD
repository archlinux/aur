pkgname=opencode-git-bin
pkgver=2.7.0.r374.g8a9267f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.7.0.r374.g8a9267f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.7.0.r374.g8a9267f/opencode-git-2.7.0.r374.g8a9267f-1-x86_64.pkg.tar.zst")
sha256sums=('b476c850ca99a2521fd3f24ef48b85395d9ae0c11fb44cd0caa1bf28f2719287')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.7.0.r374.g8a9267f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

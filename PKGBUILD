pkgname=opencode-git-bin
pkgver=2.6.7.r324.ge60e25e
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r324.ge60e25e-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r324.ge60e25e/opencode-git-2.6.7.r324.ge60e25e-1-x86_64.pkg.tar.zst")
sha256sums=('3f08df3882708436f96f0cb49b400cb9421dfada8df1cd064b82a7dbeea177a8')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r324.ge60e25e-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

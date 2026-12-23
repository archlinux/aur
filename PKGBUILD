pkgname=opencode-git-bin
pkgver=2.6.7.r253.g482409f
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.7.r253.g482409f-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.7.r253.g482409f/opencode-git-2.6.7.r253.g482409f-1-x86_64.pkg.tar.zst")
sha256sums=('cd6ebcfd6835f11bd9fc2c5bae1f9f8cead53ed996262d220a215e9115989bbf')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.7.r253.g482409f-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

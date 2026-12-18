pkgname=opencode-git-bin
pkgver=2.6.4.r160.g083d9ea
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.6.4.r160.g083d9ea-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.6.4.r160.g083d9ea/opencode-git-2.6.4.r160.g083d9ea-1-x86_64.pkg.tar.zst")
sha256sums=('952363485098f9d386a853a6f9d9baa44cad18375c2b4201677c2fd35de3eaf3')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.6.4.r160.g083d9ea-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

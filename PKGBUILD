pkgname=opencode-git-bin
pkgver=2.5.1.r5750.g1b6ff8b
pkgrel=1
pkgdesc='The open source coding agent (prebuilt dev binary)'
arch=('x86_64')
url='https://github.com/SashaMTR/opencode-git'
license=('MIT')
depends=('curl' 'fzf' 'git' 'glibc' 'icu' 'ripgrep')
provides=('opencode')
conflicts=('opencode' 'opencode-git')
options=('!strip' '!debug')
source=("opencode-git-2.5.1.r5750.g1b6ff8b-1-x86_64.pkg.tar.zst::https://github.com/SashaMTR/opencode-git/releases/download/bin-2.5.1.r5750.g1b6ff8b/opencode-git-2.5.1.r5750.g1b6ff8b-1-x86_64.pkg.tar.zst")
sha256sums=('d9c9704f19111a02d7e2c99803bf44c53b193048244498d3f889a874cbce7948')
package() {
  bsdtar -xf "$srcdir/opencode-git-2.5.1.r5750.g1b6ff8b-1-x86_64.pkg.tar.zst" -C "$pkgdir"
  rm -f "$pkgdir/.PKGINFO" "$pkgdir/.MTREE" "$pkgdir/.BUILDINFO" "$pkgdir/.INSTALL"
}

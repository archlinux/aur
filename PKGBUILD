# Prebuilt binary package published from flessan/minimalist GitHub Releases.
pkgname=minimalist-bin
pkgver=0.6.2
pkgrel=1
pkgdesc='Prebuilt terminal client for Todoist'
arch=('x86_64')
url='https://github.com/flessan/minimalist'
license=('MIT')
depends=('bash' 'ca-certificates' 'gcc-libs' 'glibc' 'util-linux' 'xdg-utils')
makedepends=('libarchive')
options=('!debug')
provides=("minimalist=${pkgver}")
conflicts=('minimalist')

_archive="minimalist-${pkgver}-${pkgrel}-x86_64-root.tar.zst"
source_x86_64=("${_archive}::https://github.com/flessan/minimalist/releases/download/v${pkgver}/${_archive}")
sha256sums_x86_64=('d915aac9247019b853f86e0ad45d998d4907d240cfc355857226aa08463a5557')

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir"
}

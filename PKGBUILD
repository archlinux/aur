# Prebuilt binary package published from flessan/minimalist GitHub Releases.
pkgname=minimalist-bin
pkgver=0.6.1
pkgrel=1
pkgdesc='Prebuilt terminal client for Todoist'
arch=('x86_64')
url='https://github.com/flessan/minimalist'
license=('MIT')
depends=('bash' 'ca-certificates' 'gcc-libs' 'glibc' 'util-linux')
makedepends=('libarchive')
options=('!debug')
provides=("minimalist=${pkgver}")
conflicts=('minimalist')

_archive="minimalist-${pkgver}-${pkgrel}-x86_64-root.tar.zst"
source_x86_64=("${_archive}::https://github.com/flessan/minimalist/releases/download/v${pkgver}/${_archive}")
sha256sums_x86_64=('0ac03b8be8671f12092f8e922fe9182fa761e177477886de4500fe01e29476d7')

package() {
    bsdtar -xpf "$srcdir/$_archive" -C "$pkgdir"
}

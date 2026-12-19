# Maintainer: javy

pkgname=archbeg
pkgver=0.2.4
pkgrel=2
pkgdesc="Software to use AUR (Arch User Repository) outside AUR."
arch=('x86_64')
url="https://codeberg.org/javy/archbeg"
license=('MIT')
depends=('curl' 'libundr' 'libarchive')
makedepends=('gcc')
provides=("${pkgname}")
conflicts=("${pkgname}")
source=("$pkgname::git+$url.git#tag=$pkgver")
sha512sums=('6f5196d0ca2d1b5ddeb5f07b79d40267b6e172024c746c50b3e75aac76c2ebc73c68abccbc4d8cc85d408f764a24a05e2f7d35a8a54a38c59e0e783f9008f5ad')

build() {
  cd "$pkgname"
  gcc -Wall -Wextra -std=c23 -pedantic -DGIT_TIMEOUT=180 src/*.c -o archbeg -lcurl -lundr -larchive
}

package() {
  cd "$pkgname"

  install -Dm755 archbeg "${pkgdir}/usr/bin/archbeg"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

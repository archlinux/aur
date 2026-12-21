# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=kir
pkgver=20261218
pkgrel=1
pkgdesc="Kernel Image Repacking: repack kernels into Android boot images and rootfs images"
arch=('any')
url="https://github.com/Linaro/kir"
license=('MIT')
depends=('bash' 'android-tools' 'coreutils' 'cpio' 'curl' 'e2fsprogs' 'file' 'gzip' 'lz4' 'tar' 'xz')
source=("$pkgname-$pkgver.tar.gz::https://github.com/Linaro/kir/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('8cb7fa246693c24ebff4e96b2dc8d2cbbe5292d64f8d6680c85c2c94268e7277')

package() {
  cd "$pkgname-$pkgver"
  install -Dm644 libhelper "$pkgdir/usr/share/kir/libhelper"
  install -Dm755 repack_boot.sh resize_rootfs.sh test_repack_boot.sh -t "$pkgdir/usr/share/kir"
  install -Dm755 lava/board_setup.sh "$pkgdir/usr/share/kir/lava/board_setup.sh"
  for tool in repack_boot resize_rootfs; do
    printf '#!/bin/sh\nexec /usr/share/kir/%s.sh "$@"\n' "$tool" > "kir-${tool//_/-}"
    install -Dm755 "kir-${tool//_/-}" "$pkgdir/usr/bin/kir-${tool//_/-}"
  done
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

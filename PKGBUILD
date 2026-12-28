# Maintainer: Marmotz <contact@marmotz.dev>
pkgname=graphene-term-bin
pkgver=0.10.0
pkgrel=1
pkgdesc='A modern, GPU-accelerated terminal emulator for Linux'
arch=('x86_64' 'aarch64')
url='https://github.com/marmotz/graphene-term'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'wayland')
optdepends=('vulkan-icd-loader: Vulkan rendering backend')
provides=('graphene-term')
conflicts=('graphene-term')
options=('!debug' '!strip')
source_x86_64=("graphene-v0.10.0-x86_64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.10.0/graphene-v0.10.0-x86_64-linux-gnu.tar.gz")
sha256sums_x86_64=('63183d77b36d467e0b50852e7d8663c716d11b208041be112345f68d88a5deb3')
source_aarch64=("graphene-v0.10.0-aarch64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.10.0/graphene-v0.10.0-aarch64-linux-gnu.tar.gz")
sha256sums_aarch64=('290a406f8ed94fdd97ac4abc15e1bdbf5798e4f512e52f2f5c8c8ff385c96dad')

package() {
  cd "graphene-v0.10.0-${CARCH}-linux-gnu"
  install -Dm755 graphene "$pkgdir/usr/bin/graphene"
  install -Dm644 graphene.desktop "$pkgdir/usr/share/applications/graphene.desktop"
  install -Dm644 graphene.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/graphene.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 LICENSE-PHOSPHOR "$pkgdir/usr/share/licenses/$pkgname/LICENSE-PHOSPHOR"
}

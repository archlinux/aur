# Maintainer: Marmotz <contact@marmotz.dev>
pkgname=graphene-term-bin
pkgver=0.8.0
pkgrel=1
pkgdesc='A modern, GPU-accelerated terminal emulator for Linux'
arch=('x86_64')
url='https://github.com/marmotz/graphene-term'
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc' 'libglvnd' 'libx11' 'libxcursor' 'libxi' 'libxkbcommon'
         'libxkbcommon-x11' 'wayland')
optdepends=('vulkan-icd-loader: Vulkan rendering backend')
provides=('graphene-term')
conflicts=('graphene-term')
options=('!debug' '!strip')
source=("graphene-v0.8.0-x86_64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.8.0/graphene-v0.8.0-x86_64-linux-gnu.tar.gz")
sha256sums=('ad8aa6df76e8fe1f09b7c59b9bbb2dca01646857dc9556db2a67b2a387b94c44')

package() {
  cd "graphene-v0.8.0-x86_64-linux-gnu"
  install -Dm755 graphene "$pkgdir/usr/bin/graphene"
  install -Dm644 graphene.desktop "$pkgdir/usr/share/applications/graphene.desktop"
  install -Dm644 graphene.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/graphene.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 LICENSE-PHOSPHOR "$pkgdir/usr/share/licenses/$pkgname/LICENSE-PHOSPHOR"
}

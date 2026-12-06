# Maintainer: Marmotz <contact@marmotz.dev>
pkgname=graphene-term-bin
pkgver=0.6.0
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
source=("graphene-v0.6.0-x86_64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.6.0/graphene-v0.6.0-x86_64-linux-gnu.tar.gz")
sha256sums=('24e189ff58b66836e0b23d865d6523d3a859f6d9e62fe3e8ef6710546057f115')

package() {
  cd "graphene-v0.6.0-x86_64-linux-gnu"
  install -Dm755 graphene "$pkgdir/usr/bin/graphene"
  install -Dm644 graphene.desktop "$pkgdir/usr/share/applications/graphene.desktop"
  install -Dm644 graphene.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/graphene.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}

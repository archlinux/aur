# Maintainer: Marmotz <contact@marmotz.dev>
pkgname=graphene-term-bin
pkgver=0.11.0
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
source_x86_64=("graphene-v0.11.0-x86_64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.11.0/graphene-v0.11.0-x86_64-linux-gnu.tar.gz")
sha256sums_x86_64=('5fe330909bb35121a57613aba6107c27a0a40a6ced7fd8d2906ad6c7aec8bd2c')
source_aarch64=("graphene-v0.11.0-aarch64-linux-gnu.tar.gz::https://github.com/marmotz/graphene-term/releases/download/v0.11.0/graphene-v0.11.0-aarch64-linux-gnu.tar.gz")
sha256sums_aarch64=('5ad022badf17abb9e241aafc0e3819a5c9fb97cacd255b12fb984dbf236527fb')

package() {
  cd "graphene-v0.11.0-${CARCH}-linux-gnu"
  install -Dm755 graphene "$pkgdir/usr/bin/graphene"
  install -Dm644 graphene.desktop "$pkgdir/usr/share/applications/graphene.desktop"
  install -Dm644 graphene.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/graphene.svg"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
  install -Dm644 LICENSE-PHOSPHOR "$pkgdir/usr/share/licenses/$pkgname/LICENSE-PHOSPHOR"
  # Absent from the tarballs of the releases that had no encrypted database.
  if [[ -f LICENSE-SQLCIPHER ]]; then
    install -Dm644 LICENSE-SQLCIPHER "$pkgdir/usr/share/licenses/$pkgname/LICENSE-SQLCIPHER"
  fi
}

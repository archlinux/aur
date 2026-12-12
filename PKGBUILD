# Maintainer: Geno Genov <ggenov@fedoraproject.org>

pkgname=clipargo-bin
_pkgname=clipargo
pkgver=0.1.2
pkgrel=1
pkgdesc='Fast, lightweight clipboard manager for Wayland (prebuilt binaries)'
arch=(x86_64 aarch64)
url='https://github.com/genogenov/clipargo'
license=('MIT OR Apache-2.0')
depends=(glib2 # libglib-2.0.so libgio-2.0.so libgobject-2.0.so
         glibc # libc.so
         gtk4 # libgtk-4.so
         gtk4-layer-shell # libgtk4-layer-shell.so
         libgcc # libgcc_s.so
         pango) # libpango-1.0.so
provides=(clipargo clipargo-cli)
conflicts=(clipargo clipargo-cli)
options=(!debug !strip)
source_x86_64=("$_pkgname-$pkgver-x86_64-linux.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64-linux.tar.gz::$url/releases/download/v$pkgver/$_pkgname-$pkgver-aarch64-linux.tar.gz")
sha256sums_x86_64=('931f9fbae8d77e45aaae39136a3f0c75f32847d366a1560b6cf2ead648c9e1c9')
sha256sums_aarch64=('1c7af133d7cbf1ecca8b7a2048143d3912203babb7602dd3cf672e6dd89d75a7')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 -t "$pkgdir/usr/bin" \
    clipargod clipargo-copy clipargo-paste clipargo-default-gui clipargo-default-gui-ctl
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" clipargod.service
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE THIRD-PARTY-LICENSES.txt
}

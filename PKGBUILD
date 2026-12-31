# Maintainer: Geno Genov <ggenov@fedoraproject.org>

pkgname=clipargo-bin
_pkgname=clipargo
pkgver=0.1.3
pkgrel=1
pkgdesc='All-in-one clipboard manager for Linux on Wayland (prebuilt binaries)'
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
sha256sums_x86_64=('3ca6e59b625c71321bf96e1f723c10b1ff78a9c996ea29d17d4ba95888b36709')
sha256sums_aarch64=('77179945dce5d2341bfee1238e77fc9db1dc5dba79a62551e6694392dc1ce0e9')

package() {
  cd "$_pkgname-$pkgver-$CARCH-linux"
  install -Dm755 -t "$pkgdir/usr/bin" \
    clipargod clipargo-copy clipargo-paste clipargo-default-gui clipargo-default-gui-ctl
  install -Dm644 -t "$pkgdir/usr/lib/systemd/user" clipargod.service
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE-MIT LICENSE-APACHE THIRD-PARTY-LICENSES.txt
}

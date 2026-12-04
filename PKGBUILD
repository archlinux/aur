# Maintainer: Jeremy Asuncion <2176050+codemonkey800@users.noreply.github.com>
pkgname=serv-cli-bin
_ver='0.1.0'
pkgver='0.1.0'
pkgrel=1
pkgdesc='A fast, single-binary static file server with a built-in file browser and viewers (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/codemonkey800/serv'
license=('MIT')
optdepends=('ffmpeg: video thumbnails and metadata')
options=('!debug')
provides=('serv-cli')
conflicts=('serv-cli' 'serv-bin')
# The binary is statically linked against musl, so there is no `depends`.
source_x86_64=("serv-cli-$_ver-x86_64.tar.xz::https://github.com/codemonkey800/serv/releases/download/v0.1.0/serv-cli-x86_64-unknown-linux-musl.tar.xz")
source_aarch64=("serv-cli-$_ver-aarch64.tar.xz::https://github.com/codemonkey800/serv/releases/download/v0.1.0/serv-cli-aarch64-unknown-linux-musl.tar.xz")
sha256sums_x86_64=('1d3a402afdd25f13ff9e01fffa502dccec4fc58edcafa0b36392f8bc47b8048e')
sha256sums_aarch64=('045f365fee6b7054c96fa3b1983f8daca0eacc61ace7d3e9032939b771d89afa')

package() {
  cd "$srcdir/serv-cli-$CARCH-unknown-linux-musl"
  install -Dm755 serv "$pkgdir/usr/bin/serv"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

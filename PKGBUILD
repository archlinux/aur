# Maintainer: Jeremy Asuncion <2176050+codemonkey800@users.noreply.github.com>
pkgname=serv-cli
_ver='0.1.0'
pkgver='0.1.0'
pkgrel=1
pkgdesc='A fast, single-binary static file server with a built-in file browser and viewers'
arch=('x86_64' 'aarch64')
url='https://github.com/codemonkey800/serv'
license=('MIT')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'nodejs' 'pnpm')
options=('!lto')
optdepends=('ffmpeg: video thumbnails and metadata')
provides=('serv-cli')
conflicts=('serv-cli-bin' 'serv-bin')
source=("$pkgname-$_ver.tar.gz::https://github.com/codemonkey800/serv/releases/download/v0.1.0/source.tar.gz")
sha256sums=('ff5ae8146629f6007f66b2ddc5079f0071fafa3a1f379f746bf4ae7a6c649e19')

prepare() {
  cd "$srcdir/serv-cli-$_ver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
  pnpm --dir web install --frozen-lockfile
}

build() {
  cd "$srcdir/serv-cli-$_ver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  pnpm --dir web run build
  # SERV_WEB_PREBUILT makes build.rs embed the web/dist built above instead of running pnpm itself.
  SERV_WEB_PREBUILT=1 cargo build --frozen --release
}

# check() is skipped on purpose: the integration tests open sockets, which is not
# reliable inside a clean chroot or sandboxed build.

package() {
  cd "$srcdir/serv-cli-$_ver"
  install -Dm755 target/release/serv "$pkgdir/usr/bin/serv"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

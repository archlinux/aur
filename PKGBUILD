# Maintainer: Jeremy Asuncion <2176050+codemonkey800@users.noreply.github.com>
pkgname=serv-cli
_ver='0.4.0'
pkgver='0.4.0'
pkgrel=1
pkgdesc='A fast, single-binary static file server with a built-in file browser and viewers'
arch=('x86_64' 'aarch64')
url='https://github.com/codemonkey800/serv'
license=('MIT')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'nodejs' 'pnpm')
options=('!lto')
optdepends=('ffmpeg: video and audio cover thumbnails, video metadata')
provides=('serv-cli')
conflicts=('serv-cli-bin' 'serv-bin')
source=("$pkgname-$_ver.tar.gz::https://github.com/codemonkey800/serv/releases/download/v0.4.0/source.tar.gz")
sha256sums=('7e347a198f2d974a8f771d6de8cd097a84bff9b71fd24cf7e8513222b7870810')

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
  # Each file is a redirect, not a pipe, so a failing serv fails the build instead of installing
  # an empty file.
  target/release/serv --completions bash > serv.bash
  target/release/serv --completions zsh > _serv
  target/release/serv --completions fish > serv.fish
  target/release/serv --manpage > serv.1
}

# check() is skipped on purpose: the integration tests open sockets, which is not
# reliable inside a clean chroot or sandboxed build.

package() {
  cd "$srcdir/serv-cli-$_ver"
  install -Dm755 target/release/serv "$pkgdir/usr/bin/serv"
  install -Dm644 serv.bash "$pkgdir/usr/share/bash-completion/completions/serv"
  install -Dm644 _serv "$pkgdir/usr/share/zsh/site-functions/_serv"
  install -Dm644 serv.fish "$pkgdir/usr/share/fish/vendor_completions.d/serv.fish"
  # makepkg compresses man pages itself (the default `zipman` option).
  install -Dm644 serv.1 "$pkgdir/usr/share/man/man1/serv.1"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 'packaging/systemd/serv@.service' "$pkgdir/usr/lib/systemd/system/serv@.service"
}

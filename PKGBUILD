# Maintainer: routakone <19749055+routakone@users.noreply.github.com>

pkgname=trctl
pkgdesc="A transmission daemon CLI"
url="https://github.com/routakone/trctl"
pkgver=2.8.0
pkgrel=1
arch=('x86_64')
license=('Apache-2.0')
source=("$pkgname-$pkgver::git+$url.git#tag=v${pkgver}")
# the scripts use rsync, flock from util-linux and systemd-cat
depends=(gcc-libs glibc sqlite bash coreutils findutils rsync util-linux systemd)
optdepends=('transmission-cli: the daemon, when it runs on this host'
            's-nail: mail when a torrent has completed')
makedepends=(cargo git mold)
sha256sums=('7be61debf6681ae21f810f469aa6136f1fd7be9e77599b39d6585d2cb648160d')
options=(strip)

backup=(
"etc/$pkgname/completed.toml"
"etc/$pkgname/completed.conf"
)

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  mold -run cargo build --frozen --release --target-dir target
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable

  local version
  version=$(./target/release/trctl --version)
  [ "$version" = "$pkgname $pkgver" ]

  mold -run cargo test --frozen --release --target-dir target
}

package() {
  cd "$pkgname-$pkgver"
  install -D -m644 configs/sysusers.conf "$pkgdir"/usr/lib/sysusers.d/"$pkgname".conf
  install -D -m644 configs/tmpfiles.conf "$pkgdir"/usr/lib/tmpfiles.d/"$pkgname".conf
  install -D -m644 configs/trmv.desktop "$pkgdir"/usr/share/applications/trmv.desktop
  install -D -m644 configs/trmv-magnet.desktop "$pkgdir"/usr/share/applications/trmv-magnet.desktop
  install -D -m644 configs/bittorrent.png "$pkgdir"/usr/share/pixmaps/trmv.png

  install -D -m755 target/release/trmv "$pkgdir"/usr/bin/trmv
  install -D -m755 target/release/trctl "$pkgdir"/usr/bin/trctl

  install -D -m755 scripts/logging.sh "$pkgdir"/usr/lib/"$pkgname"/logging.sh
  install -D -m755 scripts/move.sh "$pkgdir"/usr/lib/"$pkgname"/move.sh
  install -D -m755 scripts/completed.sh "$pkgdir"/usr/lib/"$pkgname"/completed.sh
  # tmpfiles gives it to the torrent group, which exists only after the install
  install -D -m640 scripts/completed.toml "$pkgdir"/etc/"$pkgname"/completed.toml
  install -D -m644 scripts/completed.conf "$pkgdir"/etc/"$pkgname"/completed.conf
  install -D -m644 scripts/_trctl "$pkgdir"/usr/share/zsh/site-functions/_trctl
}

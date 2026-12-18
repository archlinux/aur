# Maintainer: Yuval Adam <aur@yuv.al>
pkgname=spill-git
pkgver=0.9.0.r3.g319262f
pkgrel=1
pkgdesc='BitTorrent engine and daemon for modern swarms (development version)'
arch=('x86_64' 'aarch64')
url='https://github.com/spillrs/spill'
license=('Apache-2.0')
depends=('glibc' 'libgcc' 'sqlite')
makedepends=('cargo' 'git' 'pkgconf')
provides=("spill=$pkgver")
conflicts=('spill')
# GCC LTO objects from ring cannot link with Rust's LLVM linker.
options=('!lto')
backup=('etc/spill/spill.toml')
source=("spill::git+$url.git#branch=main"
        'spill-system.service' 'spill-user.service' 'spill.sysusers' 'spill.toml')
sha256sums=('SKIP'
            '68bfe3fe058d1fd44e0b0a72f1f081fc99bc5bfbd09cb986af7aa6b888d6faf9'
            '218e80b354f01f789ab5cbed50a5304f31e97a55386c2e6feed6ffd425f6f16a'
            '48eff72045dc86fc4a8ab0e45186aadef232d03a71029e74ac42b272824968e1'
            '7b7c0138bcbf2b9be15f75577c8216ee7979787eac3da185648075dbb8a1dc2b')

pkgver() {
  cd spill
  git describe --long --tags --match 'v[0-9]*' --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-(g[0-9a-f]+)$/\.r\1.\2/; s/-/_/g'
}

prepare() {
  cd spill
  cargo fetch --locked --target host-tuple
}

build() {
  cd spill
  export CARGO_TARGET_DIR=target LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  cargo build --frozen --release
}

package() {
  cd spill
  install -Dm755 target/release/spill "$pkgdir/usr/bin/spill"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/spill-system.service" "$pkgdir/usr/lib/systemd/system/spill.service"
  install -Dm644 "$srcdir/spill-user.service" "$pkgdir/usr/lib/systemd/user/spill.service"
  install -Dm644 "$srcdir/spill.sysusers" "$pkgdir/usr/lib/sysusers.d/spill.conf"
  install -Dm644 "$srcdir/spill.toml" "$pkgdir/etc/spill/spill.toml"
  install -dm755 \
    "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions" \
    "$pkgdir/usr/share/fish/vendor_completions.d"
  target/release/spill generate-shell-completion bash > "$pkgdir/usr/share/bash-completion/completions/spill"
  target/release/spill generate-shell-completion zsh > "$pkgdir/usr/share/zsh/site-functions/_spill"
  target/release/spill generate-shell-completion fish > "$pkgdir/usr/share/fish/vendor_completions.d/spill.fish"
}

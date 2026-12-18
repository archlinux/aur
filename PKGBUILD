# Maintainer: Yuval Adam <aur@yuv.al>
pkgname=spill-git
pkgver=0.9.2.r0.g25cfaa9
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
        'spill-system.service' 'spill-user.service' 'spill.sysusers' 'spill.tmpfiles' 'spill.toml')
sha256sums=('SKIP'
            '6338521f958cc4ec924fe1c6ffeff061f2a9ee114466ef3ef8d44f0cb6a16809'
            '63823c9811430e54479b3283abe9bee1a9b63b059520dfe561c945ab6f81fdea'
            '48eff72045dc86fc4a8ab0e45186aadef232d03a71029e74ac42b272824968e1'
            'e5cddcf77a8f559c7e391e903902d4a8f3bb73cd6df05cf5f7b6865a4ad63d11'
            '4f05efc9f70af7a4492e7dff0526d1f7d8eb6f7d8543efba0bfba62e38ac27ec')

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
  install -Dm644 "$srcdir/spill.tmpfiles" "$pkgdir/usr/lib/tmpfiles.d/spill.conf"
  install -Dm644 "$srcdir/spill.toml" "$pkgdir/etc/spill/spill.toml"
  install -dm755 \
    "$pkgdir/usr/share/bash-completion/completions" \
    "$pkgdir/usr/share/zsh/site-functions" \
    "$pkgdir/usr/share/fish/vendor_completions.d"
  target/release/spill generate-shell-completion bash > "$pkgdir/usr/share/bash-completion/completions/spill"
  target/release/spill generate-shell-completion zsh > "$pkgdir/usr/share/zsh/site-functions/_spill"
  target/release/spill generate-shell-completion fish > "$pkgdir/usr/share/fish/vendor_completions.d/spill.fish"
}

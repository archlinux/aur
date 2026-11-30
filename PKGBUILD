# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Louis Dalibard <ontake@ontake.dev>

_gitrepo=ntsc-rs
_name="${_gitrepo}-gui"
pkgname="${_name}-git"
pkgver=0.9.7.r728.8cfc510
pkgrel=1
pkgdesc='A video effect which emulates NTSC and VHS video artifacts.'
arch=('x86_64' 'aarch64')
url="https://github.com/valadaptive/${_gitrepo}"
license=('Apache-2.0 OR ISC OR MIT' 'GPL-3.0-only')
provides=("${_name}")
conflicts=("${_name}")

depends=('glibc' 'glib2' 'libgcc' 'fontconfig' 'gstreamer' 'gst-plugins-base-libs' 'hicolor-icon-theme' 'openssl' 'libwebp')
makedepends=('git' 'cargo')

source=(
  "git+$url.git"
  "${_gitrepo}.desktop"
)
sha256sums=('SKIP'
            '2382c3204625727781d42f3b9cc9ca85164048fec9ce208a7111ba14b25dfb89')

pkgver() {
  cd "${_gitrepo}/crates/gui"

  printf %s.r%s.%s \
    $(grep ^version Cargo.toml|cut -d\" -f2) \
    $(git rev-list --count HEAD) \
    $(git describe --always)
}

prepare() {
  cd "${_gitrepo}/crates/gui"

  export RUSTUP_TOOLCHAIN=stable

  # Non-reproducible: no lock file in repo.
  cargo update

  cargo fetch --locked --target host-tuple
}

build() {
  cd "${_gitrepo}/crates/gui"

  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target

  cargo build --frozen --release --all-features
}

package() {
  cd "$srcdir"

  install -Dm644 "${_gitrepo}.desktop" "$pkgdir/usr/share/applications/${_gitrepo}.desktop"

  cd "${_gitrepo}"

  for l in \
    LICENSE-APACHE-2.0 \
    LICENSE-ISC \
    LICENSE-MIT
  do
    install -Dm644 "$l" "$pkgdir/usr/share/licenses/$pkgname/$l"
  done

  install -Dm644 assets/icon.svg "$pkgdir/usr/share/icons/hicolor/symbolic/apps/${_gitrepo}.svg"

  cd crates/gui

  install -Dm755 "target/release/${_gitrepo}-standalone" "$pkgdir/usr/bin/${_name}"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-GUI"
}


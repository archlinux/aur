# Maintainer: Harsh Sharma <harsh@codelif.in>

pkgname=pawbar
pkgver=0.1.2
pkgrel=1
pkgdesc='Status bar made of kitty windows'
arch=('x86_64' 'aarch64')
url='https://github.com/nekorg/pawbar'
license=('BSD-3-Clause')
depends=('kitty>=0.42.2' 'glibc' 'libgcc')
makedepends=('git' 'go' 'rust')
optdepends=('shader-slang: shader effects'
            'ddcutil: brightness of external monitors over DDC/CI'
            'upower: battery module'
            'power-profiles-daemon: powerprofiles module'
            'networkmanager: wifi module'
            'bluez: bluetooth module'
            'pipewire-pulse: volume module (or pulseaudio)'
            'xdg-desktop-portal: idleinhibitor module'
            'libnotify: startup warnings as notifications')
source=("git+https://github.com/nekorg/pawbar.git#tag=v$pkgver?signed"
        'git+https://github.com/nekorg/pawxis.git')
sha256sums=('SKIP'
            'SKIP')
validpgpkeys=('E67627614BDDA9C01076F211F558B2A2512E1295')

prepare() {
  cd pawbar
  git submodule init
  git config submodule.vaxis.url "$srcdir/pawxis"
  git -c protocol.file.allow=always submodule update

  export GOPATH="$srcdir/go" RUSTUP_TOOLCHAIN=stable
  go mod download
  cargo fetch --locked --manifest-path native/resvg/Cargo.toml --target "$(rustc --print host-tuple)"
}

build() {
  cd pawbar
  export GOPATH="$srcdir/go" RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
  export CGO_CPPFLAGS="$CPPFLAGS" CGO_CFLAGS="$CFLAGS" CGO_CXXFLAGS="$CXXFLAGS" CGO_LDFLAGS="$LDFLAGS"
  export GOFLAGS='-buildmode=pie -trimpath -mod=readonly -modcacherw'
  make VERSION="v$pkgver" GOLDFLAGS='-linkmode=external'
}

check() {
  cd pawbar
  export GOPATH="$srcdir/go" RUSTUP_TOOLCHAIN=stable CARGO_NET_OFFLINE=true
  make test
}

package() {
  cd pawbar
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 docs/examples/pawbar.yaml -t "$pkgdir/usr/share/doc/$pkgname/examples/"
}

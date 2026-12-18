# Maintainer: mushonnip <mushonnipabu@gmail.com>
# Upstream: https://github.com/liostech/lioside

pkgname=lioside
pkgver=0.1.2
pkgrel=1
pkgdesc="Native embedded firmware IDE with PlatformIO, Lioslab 2D simulator, and ACP AI assistant"
arch=('x86_64' 'aarch64')
url="https://github.com/liostech/lioside"
license=('AGPL-3.0-only')
depends=(
  'alsa-lib'
  'cairo'
  'gdk-pixbuf2'
  'glib2'
  'gtk3'
  'hicolor-icon-theme'
  'libepoxy'
  'libpulse'
  'pango'
)
# Runtime libraries MyGo dlopen()s directly and that gtk3's own dependency
# list does not guarantee: ALSA backs the cpal (libliosim_native) audio path,
# and libpulse-simple is the PulseAudio fallback for the app audio backend.
# libfontconfig and libharfbuzz ship with the fontconfig and harfbuzz
# packages (hard dependencies of gtk3/pango), so they are not listed again.
# WebKitGTK is intentionally NOT a dependency: this app renders natively
# and never creates a web view, and MyGo loads WebKitGTK lazily only then.
# The native-simulator .so additionally needs libasound.so.2.
makedepends=('go' 'rust' 'pkgconf')
optdepends=(
  'clang: clangd language server for C/C++ IntelliSense'
  'platformio-core: PlatformIO firmware build, upload, and test'
)

# Built from source with Go + Rust. The main Go binary is pure Go
# (CGO_ENABLED=0) and loads GTK3/cairo/Pango/libepoxy at runtime via
# purego; the Lioslab simulator engine is the Rust cdylib in
# modules/liosim/rust, loaded over FFI with a wazero WASM fallback.
# Building from source (instead of repackaging the GitHub release
# tarball) keeps the package reproducible and lets makepkg strip
# and optimize the Rust library via $CFLAGS.
source=(
  "https://github.com/liostech/lioside/archive/refs/tags/v$pkgver.tar.gz"
  'lioside.desktop'
  '99-lioside-udev.rules'
)
sha256sums=(
  '415c048aace92583ac864a4da2bddbe9a6649491c90423cb92dc7284f68af83e'
  '6b2028d2915d2dd917a59fdb6d637988a63dde7950fb85cb6c79cc02ec747846'
  '72234288b00834e06335b98384f496256765a7cc116251c17e72b600acfbc1c1'
)

build() {
  cd "$srcdir/$pkgname-$pkgver"

  # Keep the Go module/build caches and the Cargo home inside $srcdir:
  # downloads are resolved from the pinned go.mod/go.sum and the
  # committed Cargo.lock (--locked also fetches the lioslab git crates
  # pinned by revision e436f8f on first build). Network access is
  # required on first build, as with other Go/Rust AUR packages.
  export GOFLAGS="-mod=mod"
  export CGO_ENABLED=0
  export GOPATH="$srcdir/gopath"
  export GOMODCACHE="$srcdir/gopath/pkg/mod"
  export GOCACHE="$srcdir/gocache"
  export CARGO_HOME="$srcdir/cargo-home"

  # Native Rust Lioslab SoC simulator library (cpal needs ALSA headers).
  cargo build --release --locked \
    --manifest-path modules/liosim/rust/Cargo.toml

  # Pure-Go IDE binary. The -X overrides mirror scripts/package-linux.sh
  # (package name/version/identifier feeds the in-app updater; AUR users
  # manage updates via pacman and may ignore the in-app prompt).
  local _ldflags="-s -w \
    -X main.appVersion=$pkgver \
    -X github.com/egoist/mygo.packageName=lioside \
    -X github.com/egoist/mygo.packageVersion=$pkgver \
    -X github.com/egoist/mygo.packageIdentifier=dev.liostech.lioside"
  go build -trimpath -ldflags="$_ldflags" -o lioside ./cmd/lioside
}

check() {
  cd "$srcdir/$pkgname-$pkgver"
  export CGO_ENABLED=0
  export GOPATH="$srcdir/gopath"
  export GOMODCACHE="$srcdir/gopath/pkg/mod"
  export GOCACHE="$srcdir/gocache"
  CGO_ENABLED=0 go test ./...
}

package() {
  cd "$srcdir/$pkgname-$pkgver"

  # CLI binary. The simulator loader probes the executable's own
  # directory and ../lib, so the native library goes to /usr/lib
  # (found via the standard load path and the ../lib probe).
  install -Dm755 lioside "$pkgdir/usr/bin/lioside"
  install -Dm755 modules/liosim/rust/target/release/libliosim_native.so \
    "$pkgdir/usr/lib/libliosim_native.so"

  # Icons: the app ships a 512x512 PNG and a scalable SVG.
  install -Dm644 assets/icon.png \
    "$pkgdir/usr/share/icons/hicolor/512x512/apps/lioside.png"
  install -Dm644 assets/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/lioside.svg"

  # Desktop entry and USB serial/JTAG/DFU udev rules.
  install -Dm644 "$srcdir/lioside.desktop" \
    "$pkgdir/usr/share/applications/lioside.desktop"
  install -Dm644 "$srcdir/99-lioside-udev.rules" \
    "$pkgdir/usr/lib/udev/rules.d/99-lioside-udev.rules"

  # License and third-party attribution notices.
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 NOTICE "$pkgdir/usr/share/doc/$pkgname/NOTICE"
}

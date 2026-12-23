# Maintainer: Gabriel <gabriel@segfault.pw>
pkgname=orangebox
pkgver=0.1.0
pkgrel=1
pkgdesc='Tamper-evident audit trail for AI coding agents'
arch=('x86_64' 'aarch64')
url='https://github.com/segfaultpw/orangebox'
license=('Apache-2.0')
depends=('systemd')
# orangebox notify calls org.freedesktop.Notifications on the session bus
# itself, through godbus, so it needs no libnotify, only a server of that
# name; Arch has no package every such server provides.
optdepends=("notification-daemon: desktop notifications of findings; any other notification server serves as well, such as the desktop environment's, dunst or mako")
makedepends=('git' 'go')
backup=('etc/orangebox/config.toml')
# The binaries are built without symbols, so a debug package would hold
# only links to files it does not ship.
options=('!debug')
install=orangebox.install
source=("git+$url.git#tag=v$pkgver")
sha256sums=('SKIP')

# Go keeps its module and build caches under $srcdir, so a makepkg outside
# a chroot writes nothing into the builder's home.
_goenv() {
  export GOPATH="$srcdir/go"
  export GOMODCACHE="$srcdir/go/pkg/mod"
  export GOCACHE="$srcdir/go-build"
  export GOFLAGS='-mod=readonly -modcacherw'
}

prepare() {
  cd "$pkgname"
  _goenv
  go mod download
}

build() {
  cd "$pkgname"
  _goenv
  # Static and not position independent on purpose, which namcap remarks
  # on: a Go PIE built without cgo asks for the dynamic loader, which reads
  # LD_PRELOAD from an environment the agent can set.
  local ldflags="-s -w -X github.com/segfaultpw/orangebox/internal/version.stamped=$pkgver"
  CGO_ENABLED=0 go build -trimpath -ldflags "$ldflags" -o build/orangebox ./cmd/orangebox
  CGO_ENABLED=0 go build -trimpath -ldflags "$ldflags" -o build/orangeboxd ./cmd/orangeboxd
}

check() {
  cd "$pkgname"
  _goenv
  # The packages whose tests set no time limits, which a busy machine would
  # break. The whole suite runs in CI for every commit.
  go test -short ./internal/{config,entry,event,fdpath,harness,redact,seal,store}
}

package() {
  cd "$pkgname"
  make DESTDIR="$pkgdir" PREFIX=/usr BINARIES_DIR=build install
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  # A tree from before the documentation was written has neither.
  if [[ -f README.md ]]; then
    install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  fi
  local doc
  for doc in docs/*.md; do
    if [[ -f $doc ]]; then
      install -Dm644 "$doc" "$pkgdir/usr/share/doc/$pkgname/${doc#docs/}"
    fi
  done
}

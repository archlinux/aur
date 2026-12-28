# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=aur-diff-check
pkgver=0.1.0
pkgrel=1
pkgdesc='Review AUR and Tangled packaging diffs with Jev through OpenRouter'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/aur-diff-check'
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
options=(
  '!debug'
  '!strip'
)
source=("aur-diff-check-${pkgver}.tar.gz::https://github.com/kzhrv/aur-diff-check/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('aa640b800d06ee0f275873318998c2049d16d577a98feedfd65fd41f3fefbedc')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:uyc6uznwijiknub7oem4uksn/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

prepare() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local MODCACHE="${GOMODCACHE:-$SRCDIR/.gomodcache}"
  install -d "$SRCDIR/.gocache"
  install -d "$MODCACHE"
  export GOCACHE="$SRCDIR/.gocache"
  export GOMODCACHE="$MODCACHE"
  export GOFLAGS="-modcacherw"
  cd "$SRCDIR/aur-diff-check-$VER"
  go mod download
}

build() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local MODCACHE="${GOMODCACHE:-$SRCDIR/.gomodcache}"
  install -d "$SRCDIR/.gocache"
  install -d "$SRCDIR/out"
  export GOCACHE="$SRCDIR/.gocache"
  export GOMODCACHE="$MODCACHE"
  export GOPROXY="off"
  export GOSUMDB="off"
  cd "$SRCDIR/aur-diff-check-$VER"
  go build "-buildvcs=false" -trimpath "-ldflags=-s -w" -o "$SRCDIR/out/aur-diff-check" ./cmd/aur-diff-check
  go build "-buildvcs=false" -trimpath "-ldflags=-s -w" -o "$SRCDIR/out/aur-diff-review" ./cmd/aur-diff-review
  go build "-buildvcs=false" -trimpath "-ldflags=-s -w" -o "$SRCDIR/out/aur-diff-hook" ./cmd/aur-diff-hook
}

check() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local MODCACHE="${GOMODCACHE:-$SRCDIR/.gomodcache}"
  install -d "$SRCDIR/.gocache"
  export GOCACHE="$SRCDIR/.gocache"
  export GOMODCACHE="$MODCACHE"
  export GOPROXY="off"
  export GOSUMDB="off"
  cd "$SRCDIR/aur-diff-check-$VER"
  go test ./hooks ./internal/hookinstall ./internal/render ./internal/review
}

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local SRC="$SRCDIR/aur-diff-check-$VER"
  install -Dm755 "$SRCDIR/out/aur-diff-check" "$PKGDIR/usr/bin/aur-diff-check"
  install -Dm755 "$SRCDIR/out/aur-diff-review" "$PKGDIR/usr/bin/aur-diff-review"
  install -Dm755 "$SRCDIR/out/aur-diff-hook" "$PKGDIR/usr/bin/aur-diff-hook"
  install -Dm644 "$SRC/hooks/aur_diff_check.lua" "$PKGDIR/usr/share/$NAME/aur_diff_check.lua"
  install -Dm644 "$SRC/README.md" "$PKGDIR/usr/share/doc/$NAME/README.md"
  install -Dm644 "$SRC/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
}

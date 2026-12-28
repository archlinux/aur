# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=kline
pkgver=0.2.1
pkgrel=1
pkgdesc='Continuation-passing process orchestration shell and Linux isolation substrate'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/kline'
license=('Apache-2.0')
depends=(
  'glibc'
  'gmp'
  'libffi'
)
makedepends=(
  'cabal-install'
  'gcc'
  'ghc'
  'ghc-static'
)
options=(
  '!debug'
  '!strip'
)
source=("kline-${pkgver}.tar.gz::https://github.com/kzhrv/kline/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('998a881fef52d90b7ca9292962d7b55a255c6da335cbb8006a994f8f7409e558')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:sepgjbygq7em6jsmg24zat3a/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

prepare() {
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  install -d "$SRCDIR/.cabal-state"
  install -Dm644 /dev/stdin "$SRCDIR/cabal.project" <<KBUILD_EOF
packages:
  kline-$VER

package *
  shared: False
  executable-dynamic: False
KBUILD_EOF
  install -Dm644 /dev/stdin "$SRCDIR/cabal.config" <<KBUILD_EOF
active-repositories: :none
KBUILD_EOF
}

build() {
  local SRCDIR="$srcdir"
  cd "$SRCDIR"
  export CABAL_DIR="$SRCDIR/.cabal-state"
  cabal "--config-file=$SRCDIR/cabal.config" build --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" exe:kline
  local BIN
  BIN="$(cabal "--config-file=$SRCDIR/cabal.config" list-bin --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" exe:kline)"
  install -Dm755 "$BIN" "$SRCDIR/kline-built"
}

check() {
  local SRCDIR="$srcdir"
  cd "$SRCDIR"
  export CABAL_DIR="$SRCDIR/.cabal-state"
  export KLINE_IN_SANDBOX="1"
  cabal "--config-file=$SRCDIR/cabal.config" test --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" kline-test "--test-show-details=direct"
}

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local SRC="$SRCDIR/kline-$VER"
  local BIN="$PKGDIR/usr/bin/kline"
  install -Dm755 "$SRCDIR/kline-built" "$BIN"
  strip --strip-unneeded "$BIN"
  install -Dm644 "$SRC/doc/kline.1" "$PKGDIR/usr/share/man/man1/kline.1"
  install -Dm644 "$SRC/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
  install -Dm644 "$SRC/README.md" "$PKGDIR/usr/share/doc/$NAME/README.md"
  install -Dm644 "$SRC/PRIMER.md" "$PKGDIR/usr/share/doc/$NAME/PRIMER.md"
  install -Dm644 "$SRC/examples/hello.kl" "$PKGDIR/usr/share/doc/$NAME/examples/hello.kl"
  install -Dm644 "$SRC/examples/pipeline.kl" "$PKGDIR/usr/share/doc/$NAME/examples/pipeline.kl"
  install -Dm644 "$SRC/examples/recipe.kl" "$PKGDIR/usr/share/doc/$NAME/examples/recipe.kl"
  install -Dm644 "$SRC/examples/sandbox.kl" "$PKGDIR/usr/share/doc/$NAME/examples/sandbox.kl"
  install -Dm644 "$SRC/examples/service.kl" "$PKGDIR/usr/share/doc/$NAME/examples/service.kl"
}

# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=maur
pkgver=0.2.1
pkgrel=2
pkgdesc='Sandboxed Arch Linux multi-forge package orchestrator powered by kline'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/maur'
license=('Apache-2.0')
depends=(
  'curl'
  'git'
  'glibc'
  'gmp'
  'libarchive'
  'libffi'
  'pacman'
  'zstd'
)
makedepends=(
  'cabal-install'
  'gcc'
  'ghc'
  'ghc-static'
)
optdepends=(
  'kline: standalone CLI for static plan verification (kline check/verify/diff) and authoring KBUILD.kl recipes'
  'maur-tangled: decentralized Tangled discovery, provenance, and publishing'
  'aur-diff-check: AI-assisted Jev/OpenRouter diff triage during maur review'
)
options=(
  '!debug'
  '!strip'
)
source=(
  "maur-${pkgver}.tar.gz::https://github.com/kzhrv/maur/archive/refs/tags/v${pkgver}.tar.gz"
  "kline-${pkgver}.tar.gz::https://github.com/kzhrv/kline/archive/refs/tags/v${pkgver}.tar.gz"
)
sha256sums=(
  'a85e090281192fcecb0ab3bb8ce6a716035799c64f42e15fb48f8097457fd6aa'
  '998a881fef52d90b7ca9292962d7b55a255c6da335cbb8006a994f8f7409e558'
)
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:u2ab75tpytaknnm657abtfxd/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

prepare() {
  local VER="$pkgver"
  local KLINE_VER='0.2.1'
  local SRCDIR="$srcdir"
  install -d "$SRCDIR/.cabal-state"
  install -Dm644 /dev/stdin "$SRCDIR/cabal.project" <<KBUILD_EOF
packages:
  maur-$VER
  kline-$KLINE_VER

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
  cabal "--config-file=$SRCDIR/cabal.config" build --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" exe:maur
  local BIN
  BIN="$(cabal "--config-file=$SRCDIR/cabal.config" list-bin --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" exe:maur)"
  install -Dm755 "$BIN" "$SRCDIR/maur-built"
}

check() {
  local SRCDIR="$srcdir"
  cd "$SRCDIR"
  export CABAL_DIR="$SRCDIR/.cabal-state"
  export MAUR_IN_SANDBOX="1"
  unset BUILDFILE
  unset BUILDDIR
  unset PKGDEST
  unset startdir
  unset srcdir
  unset pkgdirbase
  unset MAKEPKG_LIBRARY
  cabal "--config-file=$SRCDIR/cabal.config" test --offline "--prefix=/usr" "--project-file=cabal.project" "--builddir=$SRCDIR/dist" maur-test "--test-show-details=direct"
}

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local SRC="$SRCDIR/maur-$VER"
  local BIN="$PKGDIR/usr/bin/maur"
  install -Dm755 "$SRCDIR/maur-built" "$BIN"
  strip --strip-unneeded "$BIN"
  install -Dm644 "$SRC/doc/maur.1" "$PKGDIR/usr/share/man/man1/maur.1"
  install -Dm644 "$SRC/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
  install -Dm644 "$SRC/README.md" "$PKGDIR/usr/share/doc/$NAME/README.md"
  install -Dm644 "$SRC/PRIMER.md" "$PKGDIR/usr/share/doc/$NAME/PRIMER.md"
  install -Dm644 "$SRC/WORKFLOWS.md" "$PKGDIR/usr/share/doc/$NAME/WORKFLOWS.md"
  install -Dm644 "$SRC/config.kl.example" "$PKGDIR/usr/share/doc/$NAME/config.kl.example"
  install -d "$PKGDIR/usr/share/bash-completion/completions"
  "$BIN" completions bash > "$PKGDIR/usr/share/bash-completion/completions/maur"
  install -d "$PKGDIR/usr/share/zsh/site-functions"
  "$BIN" completions zsh > "$PKGDIR/usr/share/zsh/site-functions/_maur"
  install -d "$PKGDIR/usr/share/fish/vendor_completions.d"
  "$BIN" completions fish > "$PKGDIR/usr/share/fish/vendor_completions.d/maur.fish"
}

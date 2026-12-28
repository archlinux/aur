# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=kline-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Continuation-passing process orchestration shell and Linux isolation substrate (prebuilt binary)'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/kline'
license=('Apache-2.0')
depends=(
  'glibc'
  'gmp'
)
provides=("kline=${pkgver}")
conflicts=('kline')
options=(
  '!debug'
  '!strip'
)
source=("kline-${pkgver}-x86_64-linux.tar.zst::https://github.com/kzhrv/kline/releases/download/v${pkgver}/kline-${pkgver}-x86_64-linux.tar.zst")
sha256sums=('e64eeee29f8000c6ca43566e7f1ad9da9e95f1b3d278b6af0e7c4b9fbbbb9bb0')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:yv4uecwmub2ywsstb5irhdhc/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local STAGE="$SRCDIR/kline-$VER-x86_64-linux"
  install -Dm755 "$STAGE/bin/kline" "$PKGDIR/usr/bin/kline"
  install -Dm644 "$STAGE/share/man/man1/kline.1" "$PKGDIR/usr/share/man/man1/kline.1"
  install -Dm644 "$STAGE/share/licenses/kline/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
  install -Dm644 "$STAGE/share/doc/kline/README.md" "$PKGDIR/usr/share/doc/kline/README.md"
  install -Dm644 "$STAGE/share/doc/kline/PRIMER.md" "$PKGDIR/usr/share/doc/kline/PRIMER.md"
  install -Dm644 "$STAGE/share/doc/kline/examples/hello.kl" "$PKGDIR/usr/share/doc/kline/examples/hello.kl"
  install -Dm644 "$STAGE/share/doc/kline/examples/pipeline.kl" "$PKGDIR/usr/share/doc/kline/examples/pipeline.kl"
  install -Dm644 "$STAGE/share/doc/kline/examples/recipe.kl" "$PKGDIR/usr/share/doc/kline/examples/recipe.kl"
  install -Dm644 "$STAGE/share/doc/kline/examples/sandbox.kl" "$PKGDIR/usr/share/doc/kline/examples/sandbox.kl"
  install -Dm644 "$STAGE/share/doc/kline/examples/service.kl" "$PKGDIR/usr/share/doc/kline/examples/service.kl"
}

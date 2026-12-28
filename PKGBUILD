# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=aur-diff-check-bin
pkgver=0.1.0
pkgrel=1
pkgdesc='Review AUR and Tangled packaging diffs with Jev through OpenRouter (prebuilt binaries)'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/aur-diff-check'
license=('Apache-2.0')
depends=('glibc')
provides=("aur-diff-check=${pkgver}")
conflicts=('aur-diff-check')
options=(
  '!debug'
  '!strip'
)
source=("aur-diff-check-${pkgver}-x86_64-linux.tar.zst::https://github.com/kzhrv/aur-diff-check/releases/download/v${pkgver}/aur-diff-check-${pkgver}-x86_64-linux.tar.zst")
sha256sums=('dbd32b8fa355882f468d57e0360f6c9cd9e68ac7c570a4735fec0c0be90e6927')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:cepyyu22d2eocaecm3xs7krw/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local STAGE="$SRCDIR/aur-diff-check-$VER-x86_64-linux"
  install -Dm755 "$STAGE/bin/aur-diff-check" "$PKGDIR/usr/bin/aur-diff-check"
  install -Dm755 "$STAGE/bin/aur-diff-review" "$PKGDIR/usr/bin/aur-diff-review"
  install -Dm755 "$STAGE/bin/aur-diff-hook" "$PKGDIR/usr/bin/aur-diff-hook"
  install -Dm644 "$STAGE/share/aur-diff-check/aur_diff_check.lua" "$PKGDIR/usr/share/aur-diff-check/aur_diff_check.lua"
  install -Dm644 "$STAGE/share/doc/aur-diff-check/README.md" "$PKGDIR/usr/share/doc/aur-diff-check/README.md"
  install -Dm644 "$STAGE/share/licenses/aur-diff-check/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
}

# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=maur-bin
pkgver=0.2.1
pkgrel=2
pkgdesc='Sandboxed Arch Linux multi-forge package orchestrator powered by kline (prebuilt binary)'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/maur'
license=('Apache-2.0')
depends=(
  'curl'
  'git'
  'glibc'
  'gmp'
  'libarchive'
  'pacman'
  'zstd'
)
optdepends=(
  'kline: standalone CLI for static plan verification (kline check/verify/diff) and authoring KBUILD.kl recipes'
  'maur-tangled: decentralized Tangled discovery, provenance, and publishing'
  'aur-diff-check: AI-assisted Jev/OpenRouter diff triage during maur review'
)
provides=("maur=${pkgver}")
conflicts=('maur')
options=(
  '!debug'
  '!strip'
)
source=("maur-${pkgver}-x86_64-linux.tar.zst::https://github.com/kzhrv/maur/releases/download/v${pkgver}/maur-${pkgver}-x86_64-linux.tar.zst")
sha256sums=('e6669fcfcf49f36fa91c311b7208e78d531dffa2671f416077531f9e37e50a7e')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:3tcizpueamveln3ehzpy77s3/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local STAGE="$SRCDIR/maur-$VER-x86_64-linux"
  install -Dm755 "$STAGE/bin/maur" "$PKGDIR/usr/bin/maur"
  install -Dm644 "$STAGE/share/man/man1/maur.1" "$PKGDIR/usr/share/man/man1/maur.1"
  install -Dm644 "$STAGE/share/licenses/maur/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
  install -Dm644 "$STAGE/share/doc/maur/README.md" "$PKGDIR/usr/share/doc/maur/README.md"
  install -Dm644 "$STAGE/share/doc/maur/PRIMER.md" "$PKGDIR/usr/share/doc/maur/PRIMER.md"
  install -Dm644 "$STAGE/share/doc/maur/WORKFLOWS.md" "$PKGDIR/usr/share/doc/maur/WORKFLOWS.md"
  install -Dm644 "$STAGE/share/doc/maur/config.kl.example" "$PKGDIR/usr/share/doc/maur/config.kl.example"
  install -Dm644 "$STAGE/share/bash-completion/completions/maur" "$PKGDIR/usr/share/bash-completion/completions/maur"
  install -Dm644 "$STAGE/share/zsh/site-functions/_maur" "$PKGDIR/usr/share/zsh/site-functions/_maur"
  install -Dm644 "$STAGE/share/fish/vendor_completions.d/maur.fish" "$PKGDIR/usr/share/fish/vendor_completions.d/maur.fish"
}

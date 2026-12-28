# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=maur-tangled-bin
pkgver=0.2.1
pkgrel=1
pkgdesc='Tangled / AT Protocol companion bridge for maur (prebuilt binary)'
arch=('x86_64')
url='https://tangled.org/kzhrv.tngl.sh/maur'
license=('Apache-2.0')
depends=(
  'git'
  'glibc'
  'libgcc'
)
optdepends=('maur: sandboxed Arch Linux multi-forge package orchestrator')
provides=("maur-tangled=${pkgver}")
conflicts=('maur-tangled')
options=(
  '!debug'
  '!strip'
)
source=("maur-tangled-${pkgver}-x86_64-linux.tar.zst::https://github.com/kzhrv/maur/releases/download/v${pkgver}/maur-tangled-${pkgver}-x86_64-linux.tar.zst")
sha256sums=('1a0e04c08f421c392be4e85153c69416e480d55b89b96b3f34d908dc833288e0')
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:5f755ovzxomwok2cqimzvjfn/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

package() {
  local NAME="$pkgname"
  local VER="$pkgver"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local STAGE="$SRCDIR/maur-tangled-$VER-x86_64-linux"
  install -Dm755 "$STAGE/bin/maur-tangled" "$PKGDIR/usr/bin/maur-tangled"
  ln -s maur-tangled "$PKGDIR/usr/bin/tangled-maur"
  install -Dm644 "$STAGE/share/licenses/maur-tangled/LICENSE" "$PKGDIR/usr/share/licenses/$NAME/LICENSE"
}

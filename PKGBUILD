# Maintainer: Yousa-Mirage <Yousa-Mirage@foxmail.com>

pkgname=r-savvy-cli-bin
pkgver=0.11.1
pkgrel=1
pkgdesc='CLI for the savvy framework for building R packages with Rust (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/yutannihilation/savvy'
license=('MIT')

depends=(
  'gcc-libs'
  'glibc'
)

provides=(
  'r-savvy-cli'
)

conflicts=(
  'r-savvy-cli'
)

source=(
  "LICENSE-${pkgver}.md::https://raw.githubusercontent.com/yutannihilation/savvy/v${pkgver}/LICENSE.md"
)

source_x86_64=(
  "https://github.com/yutannihilation/savvy/releases/download/v${pkgver}/savvy-cli-x86_64-unknown-linux-gnu.tar.xz"
)

source_aarch64=(
  "https://github.com/yutannihilation/savvy/releases/download/v${pkgver}/savvy-cli-aarch64-unknown-linux-gnu.tar.xz"
)

sha256sums=(
  'SKIP'
)

sha256sums_x86_64=(
  'SKIP'
)

sha256sums_aarch64=(
  'SKIP'
)

package() {
  local _target

  case "$CARCH" in
    x86_64)
      _target='x86_64-unknown-linux-gnu'
      ;;
    aarch64)
      _target='aarch64-unknown-linux-gnu'
      ;;
    *)
      error "Unsupported architecture: $CARCH"
      return 1
      ;;
  esac

  install -Dm755 \
    "$srcdir/savvy-cli-${_target}/savvy-cli" \
    "$pkgdir/usr/bin/savvy-cli"

  install -Dm644 \
    "$srcdir/LICENSE-${pkgver}.md" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
}

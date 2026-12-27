# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=jvstus
pkgver=0.5.0
pkgrel=1
_bloodver=0.0.25
pkgdesc="Strict PascalCase esoteric scripting language with Scratch-style layers, Peter native Wayland UI, and Bait Rage"
arch=('x86_64' 'aarch64')
url="https://github.com/cinderflaer/jvstus"
license=('MIT')
depends=(
  'glibc'
)
makedepends=(
  'clang'
  'lld'
)
options=('!lto')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("blood-${_bloodver}-linux-x86_64.tar.gz::https://github.com/anomalyco/blood/releases/download/v${_bloodver}/blood-${_bloodver}-linux-x86_64.tar.gz")
source_aarch64=("blood-${_bloodver}-linux-arm64.tar.gz::https://github.com/anomalyco/blood/releases/download/v${_bloodver}/blood-${_bloodver}-linux-arm64.tar.gz")
noextract=(
  "blood-${_bloodver}-linux-x86_64.tar.gz"
  "blood-${_bloodver}-linux-arm64.tar.gz"
)
sha256sums=('dccde099231fba8fc2228d8cecb550d013606222a243ce7c577e2cd7a1041299')
sha256sums_x86_64=('0c5e90877eda2a174500dbe02f37b35b0c5e771a7e60919b3eb42cb517fd7e84')
sha256sums_aarch64=('68a0dd09f4386ee8a39c4120857e015fc94afa1830ca98341bb7a0fb294b2249')

prepare() {
  local blood_arch
  case "$CARCH" in
    x86_64) blood_arch="linux-x86_64" ;;
    aarch64) blood_arch="linux-arm64" ;;
    *) echo "Unsupported CARCH: $CARCH" >&2; return 1 ;;
  esac

  rm -rf "$srcdir/blood-toolchain"
  mkdir -p "$srcdir/blood-toolchain"
  tar -xzf "$srcdir/blood-${_bloodver}-${blood_arch}.tar.gz" -C "$srcdir/blood-toolchain"
}

build() {
  cd "$pkgname-$pkgver"
  export BLOOD_TOOLCHAIN=local
  export BLOOD_CC=clang
  export BLOOD_STD_STORE="$srcdir/blood-toolchain/std-store"
  export BLOOD_CACHE_DIR="$srcdir/blood-cache"
  mkdir -p build

  "$srcdir/blood-toolchain/blood" check
  "$srcdir/blood-toolchain/blood" build jvstus.main --release -o build/jvstus
}

check() {
  cd "$pkgname-$pkgver"
  export BLOOD_TOOLCHAIN=local
  export BLOOD_CC=clang
  export BLOOD_STD_STORE="$srcdir/blood-toolchain/std-store"
  export BLOOD_CACHE_DIR="$srcdir/blood-cache"

  "$srcdir/blood-toolchain/blood" test --guard
}

package() {
  cd "$pkgname-$pkgver"

  install -Dm755 "build/jvstus" "$pkgdir/usr/bin/jvstus"

  for ex in examples/*.jvstus; do
    install -Dm755 "$ex" "$pkgdir/usr/share/$pkgname/$ex"
  done

  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}

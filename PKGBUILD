# Maintainer: cinderflaer <https://github.com/cinderflaer>

pkgname=rootgate
pkgver=0.2.0
pkgrel=1
_bloodver=0.0.24
pkgdesc="Stylizable Windows-UAC-style Polkit and sudo elevation agent for Linux/Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/cinderflaer/rootgate"
license=('MIT')
depends=(
  'bash'
  'glib2'
  'glibc'
  'gtk4'
  'gtk4-layer-shell'
  'pam'
  'polkit'
)
makedepends=(
  'clang'
  'lld'
)
optdepends=(
  'sudo: passwordless Allow/Deny Wayland overlay for sudo commands'
)
options=('!lto')
install=rootgate.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
source_x86_64=("blood-${_bloodver}-linux-x86_64.tar.gz::https://github.com/anomalyco/blood/releases/download/v${_bloodver}/blood-${_bloodver}-linux-x86_64.tar.gz")
source_aarch64=("blood-${_bloodver}-linux-arm64.tar.gz::https://github.com/anomalyco/blood/releases/download/v${_bloodver}/blood-${_bloodver}-linux-arm64.tar.gz")
noextract=(
  "blood-${_bloodver}-linux-x86_64.tar.gz"
  "blood-${_bloodver}-linux-arm64.tar.gz"
)
sha256sums=('0acb6086a76471d6b1921a8983d5b0906aae77a4b6bdac77f967cd42b9e2b29b')
sha256sums_x86_64=('e17a873659d8efbc8b772a50fdfda5d4caa34918f03d69b7bbc519028aceda94')
sha256sums_aarch64=('668b100fa33ad18a6ecd06977bf758c0c24eccdcdf2ea8f813d37d83c7f483d9')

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
  "$srcdir/blood-toolchain/blood" lint
  "$srcdir/blood-toolchain/blood" build pam_rootgate --release --emit cdylib --rt-prefix rgpam -o build/pam_rootgate.so
  "$srcdir/blood-toolchain/blood" build agent.main --release -o build/rootgate-agent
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

  install -Dm755 "build/rootgate-agent" "$pkgdir/usr/bin/rootgate-agent"
  install -Dm755 "build/pam_rootgate.so" "$pkgdir/usr/lib/security/pam_rootgate.so"
  install -Dm755 "dist/rootgate-setup" "$pkgdir/usr/bin/rootgate-setup"

  install -Dm644 "themes/default.css" "$pkgdir/usr/share/rootgate/themes/default.css"
  install -Dm644 "dist/10-rootgate.sudoers" "$pkgdir/usr/share/rootgate/10-rootgate.sudoers"
  install -Dm644 "dist/rootgate-agent.service" "$pkgdir/usr/lib/systemd/user/rootgate-agent.service"
  install -Dm644 "dist/90-rootgate.preset" "$pkgdir/usr/lib/systemd/user-preset/90-rootgate.preset"

  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
}

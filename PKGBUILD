# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=pun
pkgver=0.4.12
pkgrel=1
pkgdesc="The ultrafast unified PHP toolchain. Format, lint, analyse and install your packages."
url="https://punphp.com/"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libgcc' 'pcre2')
makedepends=('cargo' 'git' 'openssl')
checkdepends=('nodejs' 'php')
source=("git+https://github.com/shipfastlabs/pun.git#tag=v${pkgver}"
        'arch-test-fixtures.patch')
b2sums=('f5ccb41d0b1d28cc4d3766ae8479cb8026a23f4e35fe543ed2803fe2df62cfdc8b47273ea8447a6ba39624674edc84d092d41087f3a6abfc7aa589663f9bcc81'
        'e7661908e9927f798173cb2311cbb2d1d36acac13a86fa99a3abd42c082bbe63b340288152355bdac91767d2ecf44d7a56c1b0047fc27b2cd3e9135827c3d742')

prepare() {
  cd "${srcdir}/${pkgname}"
  # Match the diagnostics from Arch's Bash and system PCRE2.
  patch -Np1 -i "${srcdir}/arch-test-fixtures.patch"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${srcdir}/${pkgname}"
  export CFLAGS="$CFLAGS -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${pkgname}"
  export CFLAGS="$CFLAGS -ffat-lto-objects"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  # The PSR autoloading fixtures use the revision pinned in upstream's scripts/oracle.sh.
  local fixer_commit=2cdfc1f3daf173d83a1ebb6177949b58c95de6ff
  local fixer_dir="${srcdir}/php-cs-fixer"
  git init --quiet "$fixer_dir"
  if ! git -C "$fixer_dir" cat-file -e "${fixer_commit}^{commit}" 2>/dev/null; then
    git -C "$fixer_dir" fetch --depth=1 --no-tags \
      https://github.com/PHP-CS-Fixer/PHP-CS-Fixer.git "$fixer_commit"
  fi
  git -C "$fixer_dir" checkout --quiet --detach "$fixer_commit"
  mkdir -p .oracle
  ln -sfnT "$fixer_dir" .oracle/php-cs-fixer

  # Override makepkg's debug flags to keep the test build small.
  # Exclude the development harness and tests that need external fixtures or downloads.
  RUSTFLAGS="${RUSTFLAGS:+$RUSTFLAGS }-C debuginfo=0" CARGO_INCREMENTAL=0 \
    cargo test --frozen --workspace --all-features --exclude punphp-harness -- \
      --exact --skip api_matches_php_cs_fixer --skip fixtures_match_php \
      --skip config::corpus_configs --skip oracle_blade_fixtures \
      --skip composer_plugins_run_as_composer_runs_them \
      --skip composer_plugins_run_on_composers_classes
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}/" LICENSE
}

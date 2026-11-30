# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=pun
pkgver=0.4.6
pkgrel=1
pkgdesc="The ultrafast unified PHP toolchain. Format, lint, analyse and install your packages."
url="https://punphp.com/"
arch=('x86_64' 'aarch64')
license=('MIT')
depends=('glibc' 'libgcc' 'pcre2')
makedepends=('cargo' 'git' 'openssl')
checkdepends=('nodejs' 'php')
# PHP-CS-Fixer revision pinned in upstream's scripts/oracle.sh.
_php_cs_fixer_commit=2cdfc1f3daf173d83a1ebb6177949b58c95de6ff
source=("git+https://github.com/shipfastlabs/pun.git#tag=v${pkgver}"
        'arch-test-fixtures.patch'
        "php-cs-fixer::git+https://github.com/PHP-CS-Fixer/PHP-CS-Fixer.git#commit=${_php_cs_fixer_commit}")
b2sums=('073fb2c9cc626e4857ece76155607179502712f986812db1e53061ee609cb090f54a7cd25b3310b9461974c179718cd9a0003cfc103512f99aa7e9ce72ca9648'
        'e7661908e9927f798173cb2311cbb2d1d36acac13a86fa99a3abd42c082bbe63b340288152355bdac91767d2ecf44d7a56c1b0047fc27b2cd3e9135827c3d742'
        'ff59e344d4740579884bae42c76fadedb9cd149d802e7f96219f1931c5f3c43353a78368ddeb9629bed24325a53501e1f7176121a1f0c95b55f7fc09809d887c')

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
  # The PSR autoloading fixtures use real paths in the PHP-CS-Fixer source.
  mkdir -p .oracle
  ln -sfnT "${srcdir}/php-cs-fixer" .oracle/php-cs-fixer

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

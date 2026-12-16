# Maintainer: Matt Harrison <matt@harrison.us.com>
# Maintained at: https://github.com/matt-h/aur-pkgbuilds or https://codeberg.org/matt/aur-pkgbuilds

pkgname=laravel
pkgver=0.5.5
pkgrel=1
pkgdesc="The Laravel application installer. Allows you to run laravel new."
arch=('x86_64' 'armv6h' 'armv7h' 'aarch64')
url="https://github.com/laravel/cli"
license=('MIT')
depends=('glibc' 'libgcc' 'curl' 'tar')
makedepends=('cargo')
checkdepends=('git' 'go' 'php' 'npm')
optdepends=(
  'php: PHP applications (laravel new --php) and running artisan commands'
  'composer: PHP applications (laravel new --php)'
  'php-sqlite: PHP applications using the default SQLite database (enable pdo_sqlite in /etc/php/php.ini)'
  'npm: frontend assets for PHP (unless --no-node), Rust and Go applications'
  'cargo: Rust applications (laravel new --rust), via the rust or rustup package'
  'gcc: C compiler/linker needed to build Rust applications'
  'go: Go applications (laravel new --go)'
  'git: used by Composer and npm to fetch some dependencies'
  'github-cli: offer to star the starter repository after creating an application'
)
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/laravel/cli/archive/refs/tags/v${pkgver}.tar.gz")
b2sums=('61a0e6486d403bc742ee0cfb318013b9aa9a583e5e27aee61213a9ebcf860694f6c9eec4995f464b812898a6efa6f096aa699c3bfbaec33dd7beb16ebfdf577d')

prepare() {
  cd "${srcdir}/cli-${pkgver}"

  # Disable the self-updater: updates come through pacman, not ~/.laravel/bin.
  grep -q 'update::check(interactive)?;' src/new/mod.rs
  sed -i '/update::check(interactive)?;/d' src/new/mod.rs

  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${srcdir}/cli-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --all-features
}

check() {
  cd "${srcdir}/cli-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  # finds_go_installed_by_the_cli_before_it_is_on_path drops every PATH entry containing `go`,
  # which on Arch is /usr/bin and takes npm with it. Put Go's own bin dir first and mirror the
  # rest of /usr/bin (minus go) ahead of it so the test still sees npm, git, php, etc.
  local _bin="${srcdir}/check-bin"
  rm -rf "${_bin}"
  mkdir -p "${_bin}"
  for _f in /usr/bin/*; do
    [[ ${_f##*/} == go || ${_f##*/} == gofmt ]] || ln -s "${_f}" "${_bin}/"
  done
  PATH="/usr/lib/go/bin:${_bin}:${PATH}" cargo test --frozen --all-features
}

package() {
  cd "${srcdir}/cli-${pkgver}"

  install -Dm0755 -t "${pkgdir}/usr/bin/" "target/release/${pkgname}"
  install -D -m644 "LICENSE.md" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# vim:set ts=2 sw=2 et:

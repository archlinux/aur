# Maintainer: Sergey Shatunov <me@aur.rocks>
# Contributor: Daniel M. Capella <polyzen@archlinux.org>
# Contributor: Severen Redwood <me@severen.dev>
# Contributor: Tomasz Jakub Rup <tomasz.rup@gmail.com>

pkgname=runpm
pkgver=12.29.0-runpm.1
_tag=${pkgver}
_pnpm_ver=${pkgver%%-*}
pkgver=${pkgver/-runpm/}
pkgrel=2
pkgdesc='A package manager based on pnpm. No politics.'
arch=(x86_64)
url=https://vibevm.org/runpm
license=(MIT)
depends=(sh glibc libgcc sqlite zstd)
depends_aarch64=(libatomic)
makedepends=(cargo git mold npm)
conflicts=(pnpm)
provides=("pnpm=${_pnpm_ver}")
source=(
  "git+https://github.com/vibevm/runpm.git#tag=v$_tag"
  pnpm.sh
  pnpm.fish
)
b2sums=('b952db0a51bc130f5396783683454437f52a9189103461b0a65c169498ce65f1ee3e8c3d5528aec06cbcaafb599f359d779a737fa9783789444ce258dad8b4c7'
        'f0b7eb8016921175423dc33b7bf2f47a0f79d64fa5870630ed6b423576b3ea16d5021d153f125592e36d3b179d2a6105388dcb741a0503fb7d93c50a795262e8'
        '40bf9fbad001022f2930ae4fdd9946eb3230954a011d1e7bcf86ca7efb839c001204cd342a380c9b965a9f6800d6c1fa4fdbcd116a1d9a251ea6cd1ce7c988b3')

prepare() {
  cd "$pkgname"

  # Generate pnpm/crates/deps-restorer/src/cas-loader.mjs.inc.
  catalog() { awk -v p="$1" '/^catalog:/{c=1;next} /^[^ #]/{c=0} c && $1==p":"{print $2}' pnpm-workspace.yaml; }
  npm install --prefix "${srcdir}/deps" --ignore-scripts --no-audit --no-fund \
    "enhanced-resolve@$(catalog enhanced-resolve)" "esbuild@$(catalog esbuild)"
  ln -s "${srcdir}/deps/node_modules" pnpm/esm-loader/node_modules
  node pnpm/esm-loader/scripts/bundle-runtime.mjs

  cargo fetch --locked --target host-tuple
}

build() {
  cd "$pkgname"

  export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
  export ZSTD_SYS_USE_PKG_CONFIG=1
  export RUSTFLAGS+=" -C link-args=-fuse-ld=mold"

  cargo build --frozen --release --all-features -p pnpm-cli --bin pnpm
}

package() {
  cd "$pkgname"

  install -Dm0755 "target/release/pnpm" "${pkgdir}/usr/bin/runpm"
  install -Dm0644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE

  install -Dm0644 <(target/release/pnpm completion bash) "${pkgdir}/usr/share/bash-completion/completions/${pkgname}"
  install -Dm0644 <(target/release/pnpm completion fish) "${pkgdir}/usr/share/fish/vendor_completions.d/${pkgname}.fish"
  install -Dm0644 <(target/release/pnpm completion zsh) "${pkgdir}/usr/share/zsh/site-functions/_${pkgname}"

  (
    cd "${pkgdir}/usr/bin"
    ln -s runpm pnpm
    ln -s runpm pn
    ln -s runpm pnx
    ln -s runpm pnpx
    ln -s runpm runpx
  )

  install -Dm0644 "${srcdir}/pnpm.sh" "${pkgdir}/etc/profile.d/${pkgname}.sh"
  install -Dm0644 "${srcdir}/pnpm.fish" \
    "${pkgdir}/usr/share/fish/vendor_conf.d/${pkgname}.fish"
}

# Maintainer: agony <27015 at riseup dot net>

pkgname=diffle
pkgver=0.5.7
pkgrel=1
pkgdesc='Keyboard-first diff viewer with LSP support and GitHub integration'
arch=('x86_64' 'aarch64')
url='https://github.com/moritzwilksch/diffle'
license=('Apache-2.0')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'cmake' 'nodejs' 'npm')
optdepends=('github-cli: use the token of gh auth for pull requests'
            'xdg-utils: open the review in the browser')
options=('!lto')
install=diffle.install
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('4bed867631ec87006f5059b397c382323519b5579e82de5ac16007396ab0a301')

_diffle_env() {
  export HOME="${srcdir}/home"
  export XDG_CONFIG_HOME="${HOME}/.config"
  export XDG_DATA_HOME="${HOME}/.local/share"
  export XDG_CACHE_HOME="${HOME}/.cache"
}

prepare() {
  cd "${pkgname}-${pkgver}"
  npm ci --ignore-scripts --cache "${srcdir}/npm-cache"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "${pkgname}-${pkgver}"
  npm run build
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export RUSTFLAGS+=" --remap-path-prefix=${srcdir}=/usr/src/debug/${pkgname}"
  cargo build --frozen --release
  _diffle_env
  for shell in bash fish zsh; do
    target/release/diffle completion --shell "${shell}" > "completion.${shell}"
  done
}

check() {
  cd "${pkgname}-${pkgver}"
  _diffle_env
  # Upstream tests compile every crate again in another profile
  [[ "$(target/release/diffle --version)" == "${pkgver}" ]]
  [[ "$(target/release/diffle config | grep contextLines)" == '  "contextLines": 5,' ]]
}

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 target/release/diffle -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/diffle"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/diffle.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_diffle"
}

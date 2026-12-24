# Maintainer: agony <27015 at riseup dot net>

pkgname=droast
pkgver=1.10.0
pkgrel=1
pkgdesc='Dockerfile linter that actually has opinions'
arch=('x86_64' 'aarch64')
url='https://github.com/immanuwell/dockerfile-roast'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo')
optdepends=('cosign: verify the signatures of base images'
            'grype: scan base images for vulnerabilities'
            'shellcheck: check the shell code of RUN instructions'
            'trivy: scan base images for vulnerabilities')
options=('!lto')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('78e6128f029542e5609796d1539f1a451f9ccf39fb8a5023ccc0990f91407d79')

prepare() {
  cd "dockerfile-roast-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd "dockerfile-roast-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export DROAST_VERSION="${pkgver}"
  cargo build --frozen --release
  for shell in bash fish zsh; do
    target/release/droast completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd "dockerfile-roast-${pkgver}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  export DROAST_VERSION="${pkgver}"
  # Tests of the ignore file rules expect their fixtures inside a git checkout
  mkdir -p .git
  cargo test --frozen --release -- --quiet
}

package() {
  cd "dockerfile-roast-${pkgver}"
  install -Dm755 target/release/droast -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/droast"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/droast.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_droast"
  install -Dm644 README.md DOCS.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 examples/*.toml -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
  install -Dm644 schemas/*.json -t "${pkgdir}/usr/share/doc/${pkgname}/schemas"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

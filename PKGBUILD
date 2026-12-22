# Maintainer: agony <27015 at riseup dot net>

pkgname=droast-git
pkgver=r284.3d23728
pkgrel=1
pkgdesc='Dockerfile linter that actually has opinions (git version)'
arch=('x86_64' 'aarch64')
url='https://github.com/immanuwell/dockerfile-roast'
license=('MIT')
depends=('glibc' 'libgcc')
makedepends=('cargo' 'git')
optdepends=('cosign: verify the signatures of base images'
            'grype: scan base images for vulnerabilities'
            'shellcheck: check the shell code of RUN instructions'
            'trivy: scan base images for vulnerabilities')
provides=('droast')
conflicts=('droast')
options=('!lto')
source=("droast::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd droast
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd droast
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target host-tuple
}

build() {
  cd droast
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  DROAST_VERSION="$(git describe --tags)"
  export DROAST_VERSION
  cargo build --frozen --release
  for shell in bash fish zsh; do
    target/release/droast completion "${shell}" > "completion.${shell}"
  done
}

check() {
  cd droast
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  DROAST_VERSION="$(git describe --tags)"
  export DROAST_VERSION
  cargo test --frozen --release -- --quiet
}

package() {
  cd droast
  install -Dm755 target/release/droast -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/droast"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/droast.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_droast"
  install -Dm644 README.md DOCS.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 examples/*.toml -t "${pkgdir}/usr/share/doc/${pkgname}/examples"
  install -Dm644 schemas/*.json -t "${pkgdir}/usr/share/doc/${pkgname}/schemas"
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}

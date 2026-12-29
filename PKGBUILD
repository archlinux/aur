# Maintainer: agony <27015 at riseup dot net>

pkgname=droast-bin
pkgver=1.11.0
pkgrel=1
pkgdesc='Dockerfile linter that actually has opinions (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/immanuwell/dockerfile-roast'
license=('MIT')
optdepends=('cosign: verify the signatures of base images'
            'grype: scan base images for vulnerabilities'
            'shellcheck: check the shell code of RUN instructions'
            'trivy: scan base images for vulnerabilities')
provides=("droast=${pkgver}")
conflicts=('droast')
_release="${url}/releases/download/${pkgver}"
_raw="https://raw.githubusercontent.com/immanuwell/dockerfile-roast/${pkgver}"
source=("droast-${pkgver}-README.md::${_raw}/README.md"
        "droast-${pkgver}-DOCS.md::${_raw}/DOCS.md"
        "droast-${pkgver}-LICENSE::${_raw}/LICENSE")
source_x86_64=("droast-${pkgver}-linux-x86_64::${_release}/droast-linux-x86_64")
source_aarch64=("droast-${pkgver}-linux-aarch64::${_release}/droast-linux-arm64")
sha256sums=('cd88109b1b8942311661476be1f402bc440346bcb97b0516955f7a5d559293e2'
            '46ea73e83d136e6400dfb26f48c7de0cd84e36c0c5c0b7da5455e49baa0654a7'
            '08484cbe91feba3ffef6b5c8948a03dabaeb98f9f8d2beeefc0482e128af6fdf')
sha256sums_x86_64=('da64edeb880959a989f981f7e0e2c4803deebf9a9addc980511c67fa095023f2')
sha256sums_aarch64=('8eebb445a991262f51587b9ba476bd7895b7ff0f7151636b649233466e10b8af')

build() {
  install -m755 "droast-${pkgver}-linux-${CARCH}" droast
  for shell in bash fish zsh; do
    ./droast completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 droast -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/droast"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/droast.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_droast"
  install -Dm644 "droast-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "droast-${pkgver}-DOCS.md" "${pkgdir}/usr/share/doc/${pkgname}/DOCS.md"
  install -Dm644 "droast-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

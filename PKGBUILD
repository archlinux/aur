# Maintainer: agony <27015 at riseup dot net>

pkgname=droast-bin
pkgver=1.9.0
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
sha256sums=('118b8275166ffa66596d2c1d44c564f2503c44aed14f8d2a8f4d8b91f13f15f2'
            '34c0eb70037eeb70d6c972e2fdc47be563d0fa1324f736fe6660d3080c332d69'
            '08484cbe91feba3ffef6b5c8948a03dabaeb98f9f8d2beeefc0482e128af6fdf')
sha256sums_x86_64=('0bc75a11d1b26a6fcd6848546b390ef2ae30efa49ee47a30702c27da529bd130')
sha256sums_aarch64=('3faf6695f5f9f3923290b98ff114ab0f1ad274e58ea3136dde59451cc159be41')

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

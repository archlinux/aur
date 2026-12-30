# Maintainer: agony <27015 at riseup dot net>

pkgname=droast-bin
pkgver=1.12.0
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
sha256sums=('c1b5af0256c720ed3be77e6936695c1c2bd036e8f34fb6831d306b6e3fc36a23'
            '5bcd2bda9aec282b25cf049fa151ce906c4923d0aff0a0e19bf225a96a3e8df3'
            '08484cbe91feba3ffef6b5c8948a03dabaeb98f9f8d2beeefc0482e128af6fdf')
sha256sums_x86_64=('93877b46f4e95629f2ad714e08f15115308cbdb7bd475965386d4abd44527650')
sha256sums_aarch64=('b622e8e621a279c2d923105ad5f5174e738dd68855025be944f19581b8a13d0e')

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

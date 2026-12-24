# Maintainer: agony <27015 at riseup dot net>

pkgname=droast-bin
pkgver=1.10.0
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
sha256sums=('16fa0ce692fb0cb7804f71e786cf00bb2086b570c44083d896d52e97766682e0'
            '46ea73e83d136e6400dfb26f48c7de0cd84e36c0c5c0b7da5455e49baa0654a7'
            '08484cbe91feba3ffef6b5c8948a03dabaeb98f9f8d2beeefc0482e128af6fdf')
sha256sums_x86_64=('57a5756718423fe3346e4db7aaf324291e4e336819a2f221070b4936b011a4de')
sha256sums_aarch64=('cc360b29e43cb0de046cfa3230b6ebb4f5234b62e0d21acc853896cb5d9991cf')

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

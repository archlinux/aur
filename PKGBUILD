# Maintainer: agony <27015 at riseup dot net>

pkgname=dockerfmt-bin
pkgver=1.0.0
pkgrel=1
pkgdesc='Dockerfile formatter, a modern dockfmt (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/reteps/dockerfmt'
license=('MIT')
provides=("dockerfmt=${pkgver}")
conflicts=('dockerfmt')
_release="${url}/releases/download/v${pkgver}"
_raw="https://raw.githubusercontent.com/reteps/dockerfmt/v${pkgver}"
source=("dockerfmt-${pkgver}-README.md::${_raw}/README.md"
        "dockerfmt-${pkgver}-LICENSE::${_raw}/LICENSE")
source_x86_64=("${_release}/dockerfmt-v${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${_release}/dockerfmt-v${pkgver}-linux-arm64.tar.gz")
sha256sums=('325bb06037e62c1e16f8c0a35775094c3d71e798a6fd4b96e537898c78845018'
            '304964844e8909b2e759fc086beea94b22f631ba05333806e42038b706d88cc9')
sha256sums_x86_64=('da0cd8bbb3f1b6cdbe0bc16d4e762ffb2351a69eb259d84a7ddc35bcf156e1f7')
sha256sums_aarch64=('fb361d10597b998766c72db47c4a70350832860571bb772a8b8cfc780377b7c9')

build() {
  for shell in bash fish zsh; do
    ./dockerfmt completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 dockerfmt -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/dockerfmt"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/dockerfmt.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_dockerfmt"
  install -Dm644 "dockerfmt-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "dockerfmt-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

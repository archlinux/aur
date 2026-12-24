pkgname=multica-bin
pkgver=0.17.3
pkgrel=1
pkgdesc="The open-source managed agents platform. Turn coding agents into real teammates — assign tasks, track progress, compound skills"
arch=(x86_64 aarch64)
url="https://github.com/multica-ai/multica"
license=(MIT)

depends=()
options=(!strip !debug)
conflicts=("multica")
provides=(multica)
source_x86_64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-amd64.tar.gz")
sha256sums_x86_64=('87cf76bef6fd81dab4434232e4149c97535e53f323e1b1b01d942864ba01b03a')
source_aarch64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('b655a66bcde3de46c3e4a021f4195e8a46aa7daa05ec8efe03fe2f7801d69bee')


package() {
    install -Dm755 "multica" "${pkgdir}/usr/bin/multica"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
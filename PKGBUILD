pkgname=multica-bin
pkgver=0.17.4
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
sha256sums_x86_64=('4183a3b9c33d87f5f4c94748f74ddcbbcd11a8dd7590d1d69102381b8f1bf443')
source_aarch64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('85b5afcaba26e1006a4250a758f1a9e5f9787afb9a94937d9ea07cd3a62e26ef')


package() {
    install -Dm755 "multica" "${pkgdir}/usr/bin/multica"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
pkgname=multica-bin
pkgver=0.19.2
pkgrel=2
pkgdesc="The open-source managed agents platform. Turn coding agents into real teammates — assign tasks, track progress, compound skills"
arch=(x86_64 aarch64)
url="https://github.com/multica-ai/multica"
license=(MIT)

depends=()
options=(!strip !debug)
conflicts=("multica")
provides=(multica)
source_x86_64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-amd64.tar.gz")
sha256sums_x86_64=('c418962611870d288a664713f05532398fe0e38962dd48ab47e6b4517d975c98')
source_aarch64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('ae79882bf0adc92c8e4428b9ad8ffce87b85df575bac1c70b881f4fce4ece9dc')


package() {
    install -Dm755 "multica" "${pkgdir}/usr/bin/multica"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
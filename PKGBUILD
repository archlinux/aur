pkgname=multica-bin
pkgver=0.17.2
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
sha256sums_x86_64=('0206957f9cee78fb0747952fc8db7b194dd296ebb7abc6f4ce409c90fdf0ab8b')
source_aarch64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('2234f37b83cb5680c4e8add35a4f5b00a36428b8c431d8519af4643032f5e865')


package() {
    install -Dm755 "multica" "${pkgdir}/usr/bin/multica"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
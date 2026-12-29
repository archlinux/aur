pkgname=multica-bin
pkgver=0.19.0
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
sha256sums_x86_64=('a15ba9d46ad681005b64e89d897d2938aaed67f02064ec327392e3cbb279b88f')
source_aarch64=("${url}/releases/download/v${pkgver}/multica-cli-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('359d47f9712e31ddf95dc1400ed0c6899ff57f678bf34f998f6134515e062ad5')


package() {
    install -Dm755 "multica" "${pkgdir}/usr/bin/multica"
    install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}
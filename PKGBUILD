# Maintainer: Benigno B. Junior <benignobjunior@gmail.com>
# Contributor: Fukumakoto Kure <kure dot fukukmakoto dot at gmail dot com>
pkgname=jira-cli-bin
pkgdesc='Feature-rich interactive Jira command line.'
pkgver=1.8.0
pkgrel=1
arch=('x86_64' 'i686' 'aarch64' 'armv6h')
url='https://github.com/ankitpokhrel/jira-cli'
license=('MIT')
provides=('jira')
conflicts=('jira-cli')
source=("README.md-v${pkgver}::${url}/raw/v${pkgver}/README.md")
source_x86_64=("${url}/releases/download/v${pkgver}/jira_${pkgver}_linux_x86_64.tar.gz")
source_i686=("${url}/releases/download/v${pkgver}/jira_${pkgver}_linux_i386.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/jira_${pkgver}_linux_arm64.tar.gz")
source_armv6h=("${url}/releases/download/v${pkgver}/jira_${pkgver}_linux_armv6.tar.gz")
sha256sums=('2a78b636fe1773f0416f777917c058aa8a6fbe9b8ef00374307302204dbc6903')
sha256sums_x86_64=('8de0106ad3c551316d17e07355170560e2dd467504021d0c98cc71e70c7cea27')
sha256sums_i686=('ee116e8aa03e4ea3a808d9b98e29e102c842ad361e05debfaee25e407843049a')
sha256sums_aarch64=('11e6a45a046c4c512848ac15b30342881af9ec380db2dd3a50b2d13a505d8927')
sha256sums_armv6h=('aa8fbc2b0e4b3372d306c52b1ce8184b74ca92256d19511fcf499c1ecc274468')

package() {
    local x86_64=x86_64 i686=i386 aarch64=arm64 armv6h=armv6
    cd "jira_${pkgver}_linux_${!CARCH}/bin"

    install -Dm755 jira -t "${pkgdir}/usr/bin"
    install -Dm644 ../LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
    install -Dm644 "${srcdir}/README.md-v${pkgver}" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    # shell completions
    ./jira completion bash | install -Dm644 /dev/stdin "${pkgdir}/usr/share/bash-completion/completions/jira"
    ./jira completion zsh | install -Dm644 /dev/stdin "${pkgdir}/usr/share/zsh/site-functions/_jira"
    ./jira completion fish | install -Dm644 /dev/stdin "${pkgdir}/usr/share/fish/vendor_completions.d/jira.fish"
}

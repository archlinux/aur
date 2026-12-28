# Maintainer: Bruno Gouvinhas <$(base64 --decode <<<'YnJ1bm9nb3V2aW5oYXNAZ21haWwuY29tCg==')>

pkgname=jetbrains-air-cli-bin
pkgver=3.3.0
pkgrel=1
pkgdesc="JetBrains Air CLI (stable) - Connect AI agents to JetBrains AI Platform"
arch=('x86_64' 'aarch64')
url="https://www.jetbrains.com/air/cli/"
license=('LicenseRef-JetBrains-Air-Platform')
depends=()
provides=()
conflicts=()

source=('LICENSE')
source_x86_64=("https://download.jetbrains.com/air-cli/${pkgver}/air-cli_${pkgver}_linux_x86_64.tar.gz")
source_aarch64=("https://download.jetbrains.com/air-cli/${pkgver}/air-cli_${pkgver}_linux_arm64.tar.gz")

sha256sums=('30798554f30cd138e9088b33d94ed3c88a23f30f8c6f5170c625e043ab2b230f')
sha256sums_x86_64=('b0542dea4db3a4f2ee85fc56ca850591c844e580df921ebe6e02d23ee7ad1b06')
sha256sums_aarch64=('eaf75ba045146adeeaec5aa1206f230d57740d6d7186853d240015e6ae965632')

options=('!debug')

package() {
    local readme_path
    local -a matches

    # Exactly one "air" binary must be present in the archive
    mapfile -t matches < <(find "${srcdir}" -name "air" -type f)
    if [ "${#matches[@]}" -ne 1 ]; then
        echo "error: expected exactly one 'air' binary in the archive, found ${#matches[@]}" >&2
        return 1
    fi

    readme_path=$(find "${srcdir}" -name "README.md" -type f | head -1)
    if [ -n "${readme_path}" ] && [ -f "${readme_path}" ]; then
        install -Dm644 "${readme_path}" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    fi
    
    install -Dm755 "${matches[0]}" "${pkgdir}/usr/bin/air-cli"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

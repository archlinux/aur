# Maintainer: Romain Bertrand <romaintb@noreply.codeberg.org>
pkgname=fgj-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="A command-line tool for working with Forgejo instances (including Codeberg.org) (prebuilt binary)"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://codeberg.org/romaintb/fgj"
license=('MIT')
provides=('fgj')
conflicts=('fgj')
source=("LICENSE-${pkgver}::https://codeberg.org/romaintb/fgj/raw/tag/v${pkgver}/LICENSE"
        "README-${pkgver}.md::https://codeberg.org/romaintb/fgj/raw/tag/v${pkgver}/README.md")
source_x86_64=("fgj-${pkgver}-x86_64::https://codeberg.org/romaintb/fgj/releases/download/v${pkgver}/fgj_linux_amd64")
source_aarch64=("fgj-${pkgver}-aarch64::https://codeberg.org/romaintb/fgj/releases/download/v${pkgver}/fgj_linux_arm64")
source_armv7h=("fgj-${pkgver}-armv7h::https://codeberg.org/romaintb/fgj/releases/download/v${pkgver}/fgj_linux_arm")
sha256sums=('cda9867ad26727d01e9a8a6a1cde6e8af2ac7969b40de317ff7234ddc4e383fd'
            '1da51f26329ec63c47a3a72aabc352bd3f89d7150967076ed527ad71df319534')
sha256sums_x86_64=('be6019fcafb8c8d2e600432f55b2dc7c082c05ccad1f6e225da6af07c0134c33')
sha256sums_aarch64=('629cb89fe747716f7b2479cc45093ecb472bb0ce10d54ad1a12ba1565d4922f3')
sha256sums_armv7h=('a8a6d21138ed47d70da8a9453b06630adc07a59dc70e8e3926de9e4bfe79672b')

package() {
  install -Dm755 "fgj-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/fgj"
  install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 <("${pkgdir}/usr/bin/fgj" completion bash) "${pkgdir}/usr/share/bash-completion/completions/fgj"
  install -Dm644 <("${pkgdir}/usr/bin/fgj" completion fish) "${pkgdir}/usr/share/fish/vendor_completions.d/fgj.fish"
  install -Dm644 <("${pkgdir}/usr/bin/fgj" completion zsh) "${pkgdir}/usr/share/zsh/site-functions/_fgj"
}

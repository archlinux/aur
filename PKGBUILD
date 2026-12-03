# Maintainer: JasonLandbridge
# Packaging repository: https://github.com/JasonLandbridge/Arch-Linux-AUR-Packages-Updater/tree/main/dcg

pkgname=dcg
pkgver=0.17.2 # renovate: datasource=github-releases depName=Dicklesworthstone/destructive_command_guard versioning=semver-coerced
pkgrel=1
pkgdesc="A hook that blocks destructive commands before AI coding agents run them"
arch=('x86_64')
url="https://github.com/Dicklesworthstone/destructive_command_guard"
license=('custom:MIT-with-OpenAI-Anthropic-Rider')
depends=('gcc-libs' 'glibc')
provides=('destructive-command-guard')
conflicts=('destructive-command-guard')
options=('!debug')
source=(
  "dcg-${pkgver}.tar.xz::${url}/releases/download/v${pkgver}/dcg-x86_64-unknown-linux-musl.tar.xz"
  "LICENSE::https://raw.githubusercontent.com/Dicklesworthstone/destructive_command_guard/v${pkgver}/LICENSE"
)
sha256sums=('c393d4d56b8c481dea38456e4f8829b4bb563c6f6fb541457374ac4be9928db4'
            '32a82e0a5754e72e51fae44b65a936c831c07376f21c90f5fb9e76897fcc3509')

package() {
  install -Dm755 "${srcdir}/dcg" "${pkgdir}/usr/bin/dcg"
  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

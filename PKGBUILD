# Maintainer: Ayush Bhat <tfeayush@gmail.com>
pkgname=agentty-bin
_pkgname=xibe
# pkgver is rewritten from CMakeLists.txt (project VERSION) by scripts/release.sh.
pkgver=0.9.86
pkgrel=1
pkgdesc="(agentty is now xibe; this package tracks xibe-bin) Blazing-fast Claude in your terminal — 8.8 MB static binary, sandboxed by default, one-command SSH airgap. C++26 alternative to claude-code."
arch=('x86_64' 'aarch64')
url="https://github.com/xibe-ai/xibe"
license=('MIT')
provides=('xibe' 'agentty')
conflicts=('xibe' 'xibe-bin' 'xibe-git' 'agentty')
optdepends=('openssh: for `xibe airgap`')

source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/xibe-linux-x86_64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/xibe-linux-aarch64")

# Placeholders — release.sh runs `updpkgsums` and rewrites these from the
# published SHA256SUMS before tagging the AUR commit.
sha256sums_x86_64=('6ef49a822811a1911f1037608cf62c294bae3ef3c4d4840dae2e16906a95eeb0')
sha256sums_aarch64=('4619a68ab28021907f35465e35f91bb2402da7641130b7036888813b6c0f346f')

package() {
    install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-${CARCH}" \
                   "${pkgdir}/usr/bin/${_pkgname}"
    ln -s "${_pkgname}" "${pkgdir}/usr/bin/agentty"   # the name before the rename
}

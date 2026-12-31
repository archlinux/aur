# Maintainer: Ayush Bhat <tfeayush@gmail.com>
pkgname=agentty-bin
_pkgname=xibe
# pkgver is rewritten from CMakeLists.txt (project VERSION) by scripts/release.sh.
pkgver=0.9.88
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
sha256sums_x86_64=('3b5071297f394f08d06293c5d0bc9d821867dbc210e4a54b2e44a3ff1ec7003e')
sha256sums_aarch64=('8d0dc560518c5ac0adcdfc8326712ce3417a61f00ffca91f6c659be14c189351')

package() {
    install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-${CARCH}" \
                   "${pkgdir}/usr/bin/${_pkgname}"
    ln -s "${_pkgname}" "${pkgdir}/usr/bin/agentty"   # the name before the rename
}

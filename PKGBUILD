# Maintainer: Ayush Bhat <tfeayush@gmail.com>
pkgname=agentty-bin
_pkgname=xibe
# pkgver is rewritten from CMakeLists.txt (project VERSION) by scripts/release.sh.
pkgver=0.9.83
pkgrel=1
pkgdesc="(agentty is now xibe; this package tracks xibe-bin) Blazing-fast Claude in your terminal — 8.8 MB static binary, sandboxed by default, one-command SSH airgap. C++26 alternative to claude-code."
arch=('x86_64' 'aarch64')
url="https://github.com/xibe-ai/xibe"
license=('MIT')
provides=('xibe' 'agentty')
conflicts=('xibe' 'xibe-bin' 'xibe-git' 'agentty')
optdepends=('bubblewrap: sandbox bash/diagnostics tool calls'
            'openssh: for `xibe airgap`')

source_x86_64=("${_pkgname}-${pkgver}-x86_64::${url}/releases/download/v${pkgver}/xibe-linux-x86_64")
source_aarch64=("${_pkgname}-${pkgver}-aarch64::${url}/releases/download/v${pkgver}/xibe-linux-aarch64")

# Placeholders — release.sh runs `updpkgsums` and rewrites these from the
# published SHA256SUMS before tagging the AUR commit.
sha256sums_x86_64=('3d16e274fa55566e03d94721efa0aab63567c3998450955c5af812d1ff99e88d')
sha256sums_aarch64=('63dbcbda828e6514dab02874cb600ac96e8774116b59fcac2eb3c101b5105ff4')

package() {
    install -Dm755 "${srcdir}/${_pkgname}-${pkgver}-${CARCH}" \
                   "${pkgdir}/usr/bin/${_pkgname}"
    ln -s "${_pkgname}" "${pkgdir}/usr/bin/agentty"   # the name before the rename
}

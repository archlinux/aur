# Maintainer: fr0stb1rd <fr0stb1rd@proton.me>

pkgname=openhack-bin
_pkgname=openhack
pkgver=2.1.1
pkgrel=1
pkgdesc="Local AI security scanner: reviews source code and pentests web apps you are authorized to test"
arch=('x86_64' 'aarch64')
url="https://openhack.com"
_repo="https://github.com/openhackai/OpenHack"
license=('AGPL-3.0-only')
depends=('glibc')
optdepends=(
    'docker: sandbox that pentests run in (source scans do not need it)'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}")
# The executable is a Bun standalone build: the application (JavaScript, dashboard
# assets and the pentest engine) is appended to the binary itself, so stripping it
# would destroy the payload.
options=('!strip' '!debug')

# Upstream builds and publishes the Linux archives (glibc only, no musl) on every
# GitHub release. The archive name carries no distro information, so the local file
# name carries the package name and architecture. Upstream also ships a .sha256 file
# next to each archive; the checksums below were checked against them.
# Self-update (`openhack update`, Update button in the dashboard) needs to overwrite
# the executable; it is disabled in /usr/bin, so pacman stays in charge of updates.
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_repo}/releases/download/v${pkgver}/openhack-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_repo}/releases/download/v${pkgver}/openhack-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('60e9cf0d17320bd4399d76cda72892f8280a3a2a9a79a8c5fb0e4154c54302c9')
sha256sums_aarch64=('fddd13c6f4db16409281884ecca8b8dbf8ab74af60e32764e8b62f6b6c2057e0')

package() {
    local _dir
    case "${CARCH}" in
        x86_64)  _dir="openhack-${pkgver}-linux-x64" ;;
        aarch64) _dir="openhack-${pkgver}-linux-arm64" ;;
    esac
    cd "${srcdir}/${_dir}"

    install -Dm755 openhack "${pkgdir}/usr/bin/${_pkgname}"

    # OpenHack itself is AGPL-3.0 (covered by the licenses package). The notices for
    # the embedded Bun runtime, the Inter font and the bundled dependencies are not.
    install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
        THIRD_PARTY_NOTICES.md BUN-LICENSE.md FONT-LICENSE.txt DEPENDENCY-LICENSES.txt
}

# Maintainer: mcpp-community <speak-agent@users.noreply.github.com>
#
# mcpp-bin — the prebuilt release from GitHub: the openkal bundle the upstream
# `install.sh` one-liner downloads. See tools/aur/README.md for how this is
# published to the AUR and how to bump it (tools/aur/update.sh).

pkgname=mcpp-bin
pkgver=2026.12.22.2
pkgrel=1
pkgdesc="Modern C++ build & package management tool (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/mcpp-community/mcpp"
license=('Apache-2.0')
# mcpp is an ok image started by a static runner; git is used for package-index sync.
depends=('git')
# mcpp-m = same tool (mutually exclusive); mcpp = Matsui's C preprocessor
# (extra/mcpp), which also owns /usr/bin/mcpp. No `provides=mcpp` — that name
# is the preprocessor, not us.
conflicts=('mcpp-m' 'mcpp')
# Prebuilt upstream files — do not strip/repackage them.
options=('!strip')

_relbase="https://github.com/mcpp-community/mcpp/releases/download/v${pkgver}"

# One bundle for both architectures, and the per-user launcher.
source=("mcpp-${pkgver}-openkal-bundle.tar.gz::${_relbase}/mcpp-${pkgver}-openkal-bundle.tar.gz"
        "mcpp.sh")
# pkgver and the bundle's digest are written from the release manifest
# (render_mcpp_bin.py); the values here are the template's.
sha256sums=('96c3a26e5b6f6c6443326abbbf58f417779ecbfc90994c0283ee3282a60ed005' 'SKIP')

package() {
    local _src="${srcdir}/mcpp-${pkgver}-openkal-bundle"

    # The bundle's tree, read-only and shared by all users, under /opt, holding
    # only what this machine runs:
    #   bin/mcpp                          — the bundle's launcher
    #   lib/<arch>/mcpp.oke               — mcpp, the ok image of this architecture
    #   libexec/okrun/linux-<arch>/okrun  — the platform's runner for Linux
    install -Dm755 "${_src}/bin/mcpp"                          "${pkgdir}/opt/mcpp/bin/mcpp"
    install -Dm755 "${_src}/lib/${CARCH}/mcpp.oke"              "${pkgdir}/opt/mcpp/lib/${CARCH}/mcpp.oke"
    install -Dm755 "${_src}/libexec/okrun/linux-${CARCH}/okrun" "${pkgdir}/opt/mcpp/libexec/okrun/linux-${CARCH}/okrun"

    # Per-user launcher on PATH (sets MCPP_HOME).
    install -Dm755 "${srcdir}/mcpp.sh" "${pkgdir}/usr/bin/mcpp"

    install -Dm644 "${_src}/LICENSE"   "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${_src}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}

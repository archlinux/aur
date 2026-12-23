# Maintainer: taotieren <admin@taotieren.com>

pkgname=probex-host-tools-bin
_tagname=0.2.5
pkgver=${_tagname//-/_}
pkgrel=2
pkgdesc="Rust host tools for ProbeX USB probes - Desktop, CLI, GDB server, MCP server and shared debug runtime"
arch=(x86_64)
url="https://github.com/probex-embedded/probex-host-tools"
license=('BSD-3-Clause')
provides=(${pkgname%-bin})
conflicts=(${pkgname%-bin})
depends=(
    zlib
)
makedepends=()
optdepends=(
    "probex-insight: Embedded ELF Debugger Workbench (HPMicro RISC-V)"
)
backup=()
options=(!debug !strip)
install=
_pkgname=probex-host-tools-linux
source=("${_pkgname}-x86_64_${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${_pkgname}-x86_64.tar.gz")
sha256sums=('1a45191be204fb86e6606f7a9b4fbafb3eb2d2eb4dd4a37a7d92458c3c5ea8f8')

package() {
    install -dm0755 "${pkgdir}/opt/probex-embedded/${pkgname%-bin}"
    cp -a "${srcdir}/${_pkgname}-x86_64/." "${pkgdir}/opt/probex-embedded/${pkgname%-bin}/"

    install -dm0755 "${pkgdir}/usr/bin"
    for _bin in probex-cli probex-desktop probex-fpga-programmer \
                probex-gdbserver probex-mcp probex-spi-programmer probexd; do
        ln -s "/opt/probex-embedded/${pkgname%-bin}/${_bin}" "${pkgdir}/usr/bin/${_bin}"
    done

    install -dm0755 "${pkgdir}/usr/share/licenses/${pkgname}"
    mv "${pkgdir}/opt/probex-embedded/${pkgname%-bin}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    mv "${pkgdir}/opt/probex-embedded/${pkgname%-bin}/THIRD_PARTY.md" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY.md"

    install -Dm0644 /dev/stdin "${pkgdir}/usr/lib/udev/rules.d/99-probex-host-tools.rules" <<EOF
# ProbeX USB V2.0 Debug Probes
SUBSYSTEM=="usb", ATTR{idVendor}=="34b7", ATTR{idProduct}=="8003", MODE="0666", GROUP="uucp", TAG+="uaccess"
SUBSYSTEM=="usb", ATTR{idVendor}=="34b7", ATTR{idProduct}=="e001", MODE="0666", GROUP="uucp", TAG+="uaccess"
EOF
}

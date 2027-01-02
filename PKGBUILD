# Maintainer: Alex Indigo <iam@alexindigo.com>

pkgname=t1000-bin
pkgver=0.1.3
pkgrel=1
pkgdesc='Browser for AI agents over MCP that people can watch and take over'
arch=('x86_64')
url='https://github.com/atmosphera-dev/t1000'
# T1000; Alloy; Brave and the public suffix list; Chromium and CEF; the filter lists.
# All texts are in /usr/share/licenses/t1000-bin.
license=('AGPL-3.0-or-later' 'LGPL-3.0-or-later' 'MPL-2.0' 'BSD-3-Clause' 'GPL-3.0-or-later')
depends=(
    'glibc' 'libgcc' 'libstdc++' 'alsa-lib' 'at-spi2-core' 'cairo' 'dbus' 'expat' 'glib2'
    'libcups' 'libglvnd' 'libjpeg-turbo' 'libpng' 'libwebp' 'libx11' 'libxcb' 'libxcomposite'
    'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'mesa' 'nspr' 'nss' 'pango'
    'systemd-libs' 'ttf-liberation' 'hicolor-icon-theme'
    # Without sonames: with another FFmpeg only the recorder is off, and T1000 says so.
    'ffmpeg'
)
optdepends=(
    'nvidia-utils: draw pages on graphics cards from NVIDIA (not tried yet)'
    'python: the examples in /usr/share/doc/t1000'
)
provides=("t1000=${pkgver}")
conflicts=('t1000')
options=('!strip' '!debug')
install="${pkgname}.install"
_dir="t1000-${pkgver}-linux-x64"
source=("${url}/releases/download/v${pkgver}/${_dir}.tar.zst")
sha256sums=('f9b56e6061a1a18ee562f5769933b4a91b56706c4be5384bed8c06e35ae2d0bb')

package() {
    cd "${_dir}"
    # T1000 and its engine find their files by where they are, so this stays as it is.
    install -d "${pkgdir}/usr/lib/t1000"
    cp -a lib Resources "${pkgdir}/usr/lib/t1000/"
    install -d "${pkgdir}/usr/bin"
    ln -s /usr/lib/t1000/lib/t1000 "${pkgdir}/usr/bin/t1000"
    install -m755 t1000-mcp-stdio "${pkgdir}/usr/bin/"
    install -Dm644 packaging/t1000.service -t "${pkgdir}/usr/lib/systemd/user/"
    install -d "${pkgdir}/usr/share/icons"
    cp -a packaging/icons/hicolor "${pkgdir}/usr/share/icons/"
    install -Dm644 include/t1000/* -t "${pkgdir}/usr/include/t1000/"
    install -d "${pkgdir}/usr/share/doc/t1000" "${pkgdir}/usr/share/licenses/${pkgname}"
    cp -a README.md CHANGELOG.md docs "${pkgdir}/usr/share/doc/t1000/"
    cp -a LICENSE LICENSES "${pkgdir}/usr/share/licenses/${pkgname}/"
}

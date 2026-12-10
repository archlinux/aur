# Maintainer: taotieren <admin@taotieren.com>

pkgname=ecubus-pro-bin
_tagname=0.8.70
pkgver=${_tagname//-/_}
pkgrel=1
pkgdesc="A powerful automotive ECU development tool Easy of use, Cross platform, Multi dongle, Powerful script ability, CLI support"
arch=(x86_64)
url="https://github.com/ecubus/EcuBus-Pro"
license=('Apache-2.0')
provides=(${pkgname%-bin})
conflicts=(${pkgname%-bin})
replaces=()
depends=(
    sh
    dbus
    expat
    glib2
    libgcc_s.so
    libstdc++.so
    hicolor-icon-theme
    java-runtime
    nspr
    systemd-libs
    python
    python-argparse-addons
    python-attrs
    python-beautifulsoup4
    python-bincopy
    python-can
    python-canopen
    python-charset-normalizer
    python-click
    python-colorama
    python-cryptography
    python-defusedxml
    python-deprecation
    python-docutils
    python-et-xmlfile
    python-filelock
    python-html5lib
    python-humanfriendly
    python-ldfparser
    python-lxml
    python-jinja
    python-keyring
    python-importlib-metadata
    python-markdown-it-py
    python-markdownify
    python-markupsafe
    python-mdurl
    python-msgpack
    python-openpyxl
    python-packaging
    python-pip
    python-pyelftools
    python-pygments
    python-prompt_toolkit
    python-soupsieve
    python-rich
    python-typing_extensions
    python-pyopenssl
    python-pyserial
    python-pysocks
    python-pyusb
    python-wrapt
    python-xlrd
    python-xlwt
    python-yaml
    # AUR
    python-canalystii
    python-canmatrix
    python-doipclient
    python-gs-usb
    python-ics
    python-odxtools
    python-udsoncan
)
makedepends=(
    libarchive
)
optdepends=()
backup=()
options=(!debug !strip)
install=
_pkgname=EcuBus-Pro
source=("${_pkgname}_${pkgver}_amd64.deb::${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
sha256sums=('7c07e60e821222351e89a1ed1d24278d5b2a74fa761a7147314adf3b946f1385')
noextract=("${_pkgname}_${pkgver}_amd64.deb")

package() {
    mkdir -pv ${srcdir}/${_pkgname}_${pkgver}
    bsdtar -xf ${_pkgname}_${pkgver}_amd64.deb -C ${_pkgname}_${pkgver}
    bsdtar -xf ${_pkgname}_${pkgver}/data.tar.xz -C ${pkgdir}
    cd ${srcdir}/${_pkgname}_${pkgver}/
    install -dm0755 "${pkgdir}/usr/lib/${pkgname%-bin}/"

    mv ${pkgdir}/opt/EcuBus-Pro/* ${pkgdir}/usr/lib/${pkgname%-bin}
    rm -rf ${pkgdir}/usr/lib/${pkgname%-bin}/resources/bin/esbuild{.exe,_mac}
    rm -rf ${pkgdir}/opt

    sed -i 's|/opt/EcuBus-Pro/ecubuspro|/usr/bin/ecubus-pro|g' ${pkgdir}/usr/share/applications/ecubuspro.desktop

    install -Dm0755 /dev/stdin ${pkgdir}/usr/bin/${pkgname%-bin} <<EOF
#!/bin/sh

exec /usr/lib/${pkgname%-bin}/ecubuspro "\$@"
EOF
    install -Dm0755 /dev/stdin ${pkgdir}/usr/bin/ecb_cli <<EOF
#!/bin/sh

cd /usr/lib/ecubus-pro/resources/app.asar.unpacked/resources/lib/

./ecb_cli "\$@"
EOF
}

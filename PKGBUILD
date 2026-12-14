# Maintainer: taotieren <admin@taotieren.com>

pkgname=ofdgo
pkgver=1.3.11
pkgrel=1
pkgdesc="Native cross-platform pure-Go OFD / PDF / XPS rendering and viewing tool (with virtual printer)"
arch=($CARCH)
url="https://github.com/xiaoqidun/ofdgo"
license=('Apache-2.0')
provides=(${pkgname} ofdgo-printer)
conflicts=(${pkgname} ofdgo-printer)
#replaces=(${pkgname})
depends=(
    hicolor-icon-theme
)
optdepends=(
    'cups: OpenPrinting CUPS - daemon package'
    'cups-filters: OpenPrinting CUPS Filters'
)
makedepends=(
    git
    go
)
backup=()
options=('!debug')
install=${pkgname}.install
source=(
    "${pkgname}::git+${url}.git#tag=v${pkgver}"
    "${pkgname}.install"
)
sha256sums=('14f3b0841ee53667953305c1b3c8b02b603087709a5118b1a495fcc5ecc9f9cd'
            '49cd0bf7ce53fdea69f65ac4f9be5b13842cea8d6349a3a9c767ea2a716f9c8b')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgname}"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

    mkdir -pv build/
    go build -o build/ofdgo ./cmd/webview
    go build -o build/ofdgo-printer ./cmd/printer
}

package() {
    cd "${srcdir}/${pkgname}"

    install -vDm0755 build/${pkgname} -t ${pkgdir}/usr/bin/
    install -vDm0755 build/ofdgo-printer -t ${pkgdir}/usr/bin/
    install -vdm0755 ${pkgdir}/var/lib/ofdgo-printer/output
    install -vDm0644 /dev/stdin ${pkgdir}/usr/lib/systemd/system/ofdgo-printer.service <<'EOF'
[Unit]
Description=OFDGo Virtual Printer (IPP Everywhere)
Documentation=https://github.com/xiaoqidun/ofdgo

[Service]
Type=simple
DynamicUser=yes
StateDirectory=ofdgo-printer
StateDirectoryMode=0755
ExecStart=/usr/bin/ofdgo-printer -listen 127.0.0.1:8631 -output /var/lib/ofdgo-printer/output
Restart=on-failure
RestartSec=2
TimeoutStopSec=10
NoNewPrivileges=yes
PrivateTmp=yes
ProtectSystem=strict
ProtectHome=yes

[Install]
WantedBy=multi-user.target
EOF
    install -vDm0644 assets/webui/ofdgo.png -t ${pkgdir}/usr/share/icons/hicolor/512x512/apps/
    install -vDm0644 assets/webui/ofdgo.svg -t ${pkgdir}/usr/share/icons/hicolor/scalable/apps/
    install -vDm0644 *.md -t ${pkgdir}/usr/share/doc/${pkgname}/
    install -vDm0644 NOTICE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -vDm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
    install -vDm0644 /dev/stdin ${pkgdir}/usr/share/applications/${pkgname}.desktop <<EOF
[Desktop Entry]
Type=Application
Version=1.0
Name=ofdgo
Name[zh_CN]=ofdgo
GenericName=OFD / PDF / XPS Document Viewer
GenericName[zh_CN]=OFD / PDF / XPS 文档阅读器
Comment=Native cross-platform pure-Go OFD / PDF / XPS rendering and viewing tool
Comment[zh_CN]=原生跨平台纯 Go 语言 OFD / PDF / XPS 渲染与阅读工具
Exec=ofdgo %F
Icon=ofdgo
Terminal=false
StartupNotify=true
Categories=Office;Viewer;
MimeType=application/ofd;application/pdf;application/vnd.ms-xpsdocument;application/oxps;
EOF
    install -vDm0644 /dev/stdin ${pkgdir}/usr/share/mime/packages/${pkgname}.xml <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<mime-info xmlns="http://www.freedesktop.org/standards/shared-mime-info">
  <mime-type type="application/ofd">
    <comment>Open Fixed-layout Document</comment>
    <comment xml:lang="zh_CN">OFD 文档</comment>
    <glob pattern="*.ofd"/>
  </mime-type>
    <mime-type type="application/vnd.ms-xpsdocument">
    <comment>XML Paper Specification Document</comment>
    <comment xml:lang="zh_CN">XPS 文档</comment>
    <glob pattern="*.xps"/>
  </mime-type>
  <mime-type type="application/oxps">
    <comment>Open XML Paper Specification Document</comment>
    <comment xml:lang="zh_CN">OpenXPS 文档</comment>
    <glob pattern="*.oxps"/>
  </mime-type>
</mime-info>
EOF
}

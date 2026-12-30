# Maintainer: taotieren <admin@taotieren.com>

pkgname=zteplus
pkgver=2.4.2
pkgrel=1
pkgdesc="Zero-flash enhancement for stock ZTE routers"
arch=($CARCH)
url="https://github.com/MiohalationM/zteplus"
license=('GPL-3.0-or-later')
provides=(${pkgname})
conflicts=(${pkgname})
# replaces=(${pkgname})
depends=(hicolor-icon-theme)
makedepends=(
    go
    git
)
optdepends=()
backup=()
options=(!debug !strip !lto)
source=("${pkgname}::git+${url}.git#tag=v${pkgver}")
sha256sums=('0c22ff247853ae657349e6e2da75a7ce8020cbcd9101e975d35a92e5fa9fed6e')

prepare() {
    git -C "${srcdir}/${pkgname}" clean -dfx
}

build() {
    cd "${srcdir}/${pkgname}/src/zteplus/"
    export CGO_CPPFLAGS="${CPPFLAGS}"
    export CGO_CFLAGS="${CFLAGS}"
    export CGO_CXXFLAGS="${CXXFLAGS}"
    export CGO_LDFLAGS="${LDFLAGS}"
    export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

    mkdir -pv ${srcdir}/${pkgname}/build/
    go build -o ${srcdir}/${pkgname}/build .
}

package() {
    cd "${srcdir}/${pkgname}"
    install -Dm755 build/zteplus "${pkgdir}/usr/bin/${pkgname}"
    install -Dm644 web/src/mark.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname}.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=ZTEPlus
GenericName=ZTE Router Toolbox
Comment=Zero-flash enhancement for stock ZTE routers
Icon=zteplus
Exec=sh -c "exec zteplus --listen 127.0.0.1:9099 --data-dir \\$HOME/.local/share/zteplus --runtime-dir \\$XDG_RUNTIME_DIR/zteplus"
Terminal=true
Categories=Network;System;
StartupNotify=false
EOF
    install -Dm644 /dev/stdin "${pkgdir}/usr/lib/systemd/system/${pkgname}.service" <<'EOF'
[Unit]
Description=ZTEPlus Web Console
Documentation=https://github.com/MiohalationM/zteplus

[Service]
Type=simple
ExecStart=/usr/bin/zteplus --listen 127.0.0.1:9099 --data-dir /var/lib/zteplus --runtime-dir /run/zteplus
StateDirectory=zteplus
RuntimeDirectory=zteplus
Restart=on-failure
RestartSec=5
NoNewPrivileges=true
PrivateTmp=true
ProtectSystem=strict
ProtectHome=true
ReadWritePaths=/var/lib/zteplus /run/zteplus

[Install]
WantedBy=multi-user.target
EOF
    install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

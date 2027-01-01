# Maintainer: colegeming <collegeming@outlook.com>

pkgname=snishaper-bin
pkgver=1.31.0
pkgrel=1
pkgdesc='Local proxy to bypass SNI blocking via ECH injection, TLS fragmentation, QUIC and a TUN device (prebuilt binary)'
arch=('x86_64' 'aarch64')
url='https://github.com/SnishaperTeam/SniShaper'
license=('AGPL-3.0-only')
# Wails v3 + GTK4 + WebKitGTK 6.0 frontend. The TUN/route plumbing speaks
# netlink directly, so no iproute2 hard-dep; offer it as optional for users
# whose rules shells out to `ip`.
depends=('gtk4' 'webkitgtk-6.0')
optdepends=('iproute2: if your ruleset invokes the `ip` command')
provides=('snishaper')
conflicts=('snishaper')
options=('!strip')
# Source local names are version-tagged (filename::url syntax) because the
# upstream asset name is version-independent ("snishaper-linux-amd64.tar.gz"
# for every release). Without the rename, makepkg/yay reuse the previous
# version's cached download under the same filename and the sha256 check
# fails on every upgrade.
#
# The icon and LICENSE come from the repo at the release tag (see [extras] in
# metadata.toml); their URLs and checksums are filled in by the updater. They
# are arch-independent but must be listed in each arch array: makepkg uses only
# the array matching $CARCH, so there is no duplicate-download conflict.
source_x86_64=(
    "snishaper-${pkgver}-linux-x64.tar.gz::https://github.com/SnishaperTeam/SniShaper/releases/download/v1.31.0/snishaper-linux-x64.tar.gz"
    "snishaper-${pkgver}-icon.png::https://raw.githubusercontent.com/SnishaperTeam/SniShaper/v1.31.0/Assets/AppList.targetsize-256_altform-unplated.png"
    "snishaper-${pkgver}-LICENSE::https://raw.githubusercontent.com/SnishaperTeam/SniShaper/v1.31.0/LICENSE"
)
sha256sums_x86_64=(
    'd0aa1f3b5eb4b9076b483dd9c166c1bbb987378873c37866d152bb820a6f3837'
    'c8c6fb14ef896c6fe2a3d65632445bb1d01a3c78796f3ed494e0592bf329d40b'
    'c5eff629585943267ed86f097e340df0146c3844a0f4ae8a07afd06f50c44cb8'
)
source_aarch64=(
    "snishaper-${pkgver}-linux-arm64.tar.gz::https://github.com/SnishaperTeam/SniShaper/releases/download/v1.31.0/snishaper-linux-arm64.tar.gz"
    "snishaper-${pkgver}-icon.png::https://raw.githubusercontent.com/SnishaperTeam/SniShaper/v1.31.0/Assets/AppList.targetsize-256_altform-unplated.png"
    "snishaper-${pkgver}-LICENSE::https://raw.githubusercontent.com/SnishaperTeam/SniShaper/v1.31.0/LICENSE"
)
sha256sums_aarch64=(
    'd31a82b64fadcd4eeec6119919d560a0e027c0f511d3270805b4d44f265be01a'
    'c8c6fb14ef896c6fe2a3d65632445bb1d01a3c78796f3ed494e0592bf329d40b'
    'c5eff629585943267ed86f097e340df0146c3844a0f4ae8a07afd06f50c44cb8'
)

package() {
    local appdir="${pkgdir}/opt/snishaper"

    # Upstream tarball layout: ./SniShaper ./config/ ./rules/
    install -d "${appdir}"
    cp -a SniShaper config rules "${appdir}/"
    chmod 755 "${appdir}/SniShaper"

    # The binary reads config/ and rules/ from its working directory (upstream
    # documents `sudo ./SniShaper` run from the extracted archive), so cd into
    # /opt/snishaper before exec. TUN setup requires root -- run as
    # `sudo snishaper`, or grant cap_net_admin / a polkit rule yourself.
    install -Dm755 /dev/stdin "${pkgdir}/usr/bin/snishaper" <<'EOF'
#!/bin/bash
cd /opt/snishaper
exec ./SniShaper "$@"
EOF

    install -Dm644 "${srcdir}/snishaper-${pkgver}-icon.png" \
        "${pkgdir}/usr/share/icons/hicolor/256x256/apps/snishaper.png"

    install -Dm644 /dev/stdin \
        "${pkgdir}/usr/share/applications/snishaper.desktop" <<'EOF'
[Desktop Entry]
Name=SniShaper
Comment=Bypass SNI blocking via ECH injection, TLS fragmentation, QUIC and TUN
Comment[zh_CN]=通过 ECH 注入、TLS 分片、QUIC 与 TUN 绕过 SNI 阻断
Exec=snishaper %U
Icon=snishaper
Terminal=false
Type=Application
Categories=Network;P2P;
StartupWMClass=SniShaper
EOF

    install -Dm644 "${srcdir}/snishaper-${pkgver}-LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

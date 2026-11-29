# Maintainer: taotieren <admin@taotieren.com>

pkgname=visionmpv-bin
_tagname=1.38.7
pkgver=${_tagname//-/+}
pkgrel=1
pkgdesc="VisionMPV Cinema Media Player (uses system mpv)"
arch=('x86_64')
url="https://github.com/sunweike/VisionMPV"
license=('GPL-2.0-only' 'LGPL-2.1-only' 'MPL-2.0' 'MIT')
# Use the system mpv instead of the bundled one. The bundled binary targets
# Ubuntu 24.04 and needs SONAMEs no longer shipped by Arch; system mpv avoids
# that ABI mismatch at the cost of edge264mvc / 3D MVC / --vision-stereo3d-out.
depends=(
    ffmpeg
    hicolor-icon-theme
    mpv
)
optdepends=(
    'gtk3: vision-desktop WebView UI'
    'webkit2gtk-4.1: vision-desktop WebView UI'
    'noto-fonts-cjk: CJK subtitles and UI fonts'
    'curl: STRM / online resources'
    'rclone: WebDAV mount helper'
    'xorg-xrandr: runtime screen resolution helper'
)
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
install=${pkgname}.install
options=('!strip' '!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${_tagname}/VisionMPV-Linux-${CARCH}-v${_tagname}.tar.gz"
        "${pkgname}.install")
sha256sums=('2241f63e655d3ed11b5c65702e882d79517f833a6112470c67c1864433ef7228'
            '9ba579bf91e450dff773dcd141ddc6a45fd0baf0cdf373a0288884d0f4044840')
noextract=("${pkgname}-${_tagname}.tar.gz")

prepare() {
    rm -rf "${srcdir}/VisionMPV-Linux-${CARCH}-v${_tagname}"
    bsdtar -xf "${srcdir}/${pkgname}-${_tagname}.tar.gz" --no-same-owner --no-same-permissions -C "${srcdir}"
}

package() {
    local _appdir="${pkgdir}/opt/${pkgname%-bin}"
    local _srcdir="${srcdir}/VisionMPV-Linux-${CARCH}-v${_tagname}"

    install -dvm755 "${_appdir}" "${pkgdir}/usr/bin" \
        "${pkgdir}/usr/share/applications" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps" \
        "${pkgdir}/usr/share/licenses/${pkgname}" \
        "${pkgdir}/usr/share/doc/${pkgname}" \
        "${pkgdir}/usr/lib/systemd/user"

    cp -a "${_srcdir}"/. "${_appdir}/"

    # Drop the bundled player and its private libraries (wrong SONAMEs on Arch).
    rm -rf "${_appdir}/mpv" "${_appdir}/lib" \
        "${_appdir}/VisionMPV.sh" "${_appdir}/vision-mpv.sh" \
        "${_appdir}/install-desktop.sh" "${_appdir}/版本.txt"

    chown -R root:root "${_appdir}"
    find "${_appdir}" -type d -exec chmod 755 {} +
    find "${_appdir}" -type f -exec chmod 644 {} +
    find "${_appdir}" -type l -exec chmod 755 {} +
    chmod 755 "${_appdir}"/{vision-desktop,vision-server,vst3-scan-helper}

    # Desktop launcher using the system mpv.
    install -vDm755 /dev/stdin "${_appdir}/visionmpv-launch" <<EOF
#!/usr/bin/env bash
set -euo pipefail
APP_DIR=/opt/${pkgname%-bin}
export VISION_MPV_BIN="\${VISION_MPV_BIN:-/usr/bin/mpv}"
export MPV_HOME="\${MPV_HOME:-\${APP_DIR}/portable_config}"
# Must be user-writable: vision-desktop writes vision.db and endpoint tokens here.
export VISION_CONFIG_DIR="\${VISION_CONFIG_DIR:-\${XDG_STATE_HOME:-\$HOME/.local/state}/${pkgname%-bin}}"
mkdir -p "\${VISION_CONFIG_DIR}"
export PATH="\${APP_DIR}:\$PATH"
exec "\${APP_DIR}/vision-desktop" "\$@"
EOF

    install -vDm755 /dev/stdin "${_appdir}/visionmpv-mpv" <<EOF
#!/usr/bin/env bash
set -euo pipefail
APP_DIR=/opt/${pkgname%-bin}
export MPV_HOME="\${MPV_HOME:-\${APP_DIR}/portable_config}"
exec /usr/bin/mpv --config-dir="\${MPV_HOME}" "\$@"
EOF

    ln -sf "/opt/${pkgname%-bin}/visionmpv-launch" "${pkgdir}/usr/bin/${pkgname%-bin}"
    ln -sf "/opt/${pkgname%-bin}/visionmpv-mpv" "${pkgdir}/usr/bin/vision-mpv"
    ln -sf "/opt/${pkgname%-bin}/vision-server" "${pkgdir}/usr/bin/vision-server"

    install -vDm644 "${_srcdir}/icons/vision-mpv.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/vision-mpv.png"

    install -vDm644 /dev/stdin "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop" <<EOF
[Desktop Entry]
Type=Application
Version=1.0
Name=VisionMPV
Name[zh_CN]=视界 MPV
GenericName=Media Player
GenericName[zh_CN]=家庭影院播放器
Comment=VisionMPV Cinema Media Player & Library
Comment[zh_CN]=视界 MPV 家庭影院播放器与媒体中心
Exec=/usr/bin/${pkgname%-bin} %U
TryExec=/usr/bin/${pkgname%-bin}
Icon=vision-mpv
Terminal=false
Categories=AudioVideo;Audio;Video;Player;TV;
Keywords=mpv;video;movie;cinema;bluray;3d;mvc;hdr;vision;
StartupNotify=true
StartupWMClass=VisionMPV
MimeType=video/mp4;video/x-matroska;video/webm;video/mpeg;video/mp2t;video/quicktime;video/x-msvideo;video/x-flv;video/ogg;audio/mpeg;audio/flac;audio/ogg;audio/opus;audio/x-wav;audio/aac;audio/mp4;application/x-cd-image;application/x-mpegurl;audio/x-mpegurl;application/vnd.apple.mpegurl;
Actions=DirectPlayer;

[Desktop Action DirectPlayer]
Name=Open Directly in mpv
Name[zh_CN]=直接启动 mpv 内核
Exec=/usr/bin/vision-mpv %U
EOF

    # User service: same data dir as desktop mode (~/.local/state/visionmpv),
    # no dedicated system user. Optional per-user config:
    #   ~/.config/visionmpv/visionmpv.env
    install -vDm644 /dev/stdin "${pkgdir}/usr/share/doc/${pkgname}/visionmpv.env.example" <<EOF
# Copy to ~/.config/visionmpv/visionmpv.env and edit as needed.
# See vision-server --help for all options.
VISION_ADDR=127.0.0.1:17889
# VISION_CONFIG_DIR=\${XDG_STATE_HOME:-\$HOME/.local/state}/visionmpv
# VISION_DATA_ROOT=\${XDG_STATE_HOME:-\$HOME/.local/state}/visionmpv
VISION_MPV_BIN=/usr/bin/mpv
# VISION_API_TOKEN=change-me
# VISION_ALLOWED_HOSTS=example.com,localhost
# VISION_PUBLIC_BASE_URL=http://192.168.1.50:17889
EOF

    install -vDm644 /dev/stdin "${pkgdir}/usr/lib/systemd/user/${pkgname%-bin}.service" <<EOF
[Unit]
Description=VisionMPV media server (Web / WebDAV / remote control)
Documentation=${url}
After=network.target

[Service]
Type=simple
Environment=VISION_MPV_BIN=/usr/bin/mpv
Environment=VISION_CONFIG_DIR=%h/.local/state/visionmpv
Environment=VISION_DATA_ROOT=%h/.local/state/visionmpv
Environment=VISION_ADDR=127.0.0.1:17889
EnvironmentFile=-%E/visionmpv/visionmpv.env
ExecStart=/opt/${pkgname%-bin}/vision-server
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
EOF

    install -vDm644 "${_srcdir}/README-Linux.txt" -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm644 "${_srcdir}/版本.txt" "${pkgdir}/usr/share/licenses/${pkgname}/VERSION"
    cp -a "${_srcdir}/licenses/." "${pkgdir}/usr/share/licenses/${pkgname}/"
}

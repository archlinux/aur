# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
#
# WorkFort desktop app (Go + WebKitGTK) at /usr/bin/workfort, plus the headless
# service shell/proxy (scope-server) at /usr/bin/workfort-server and the
# optional sudo approval service (docs/sudo-approver.md) and the service of a
# computer that a Fort manages (docs/workfort-device.md).
# pacman updates them: they are built without the tag direct_download.
pkgname=workfort
pkgver=0.208.1
pkgrel=1
pkgdesc='Desktop app for Sharkfin chat and fort services, plus the headless service shell'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Scope'
license=('Apache-2.0')
# at-spi2-core: libatk-1.0 is linked directly (ATK guard).
# bubblewrap, xdg-dbus-proxy: WebKit's sandbox, without which the app won't start.
# GStreamer plugins for <video>/<audio> in WebKitGTK (webkit2gtk-4.1 only
# pulls in the GStreamer libraries, not the plugins):
#   gst-plugins-base: playbin/decodebin, typefind, appsrc/appsink, GL and
#                     converters; Ogg demux, Vorbis, Opus, Theora.
#   gst-plugins-good: MP4 demux (isomp4), WebM/Matroska demux, VP8/VP9,
#                     MP3 (mpg123, mpegaudioparse), AAC parse, autoaudiosink
#                     and PulseAudio sink.
#   gst-libav:        H.264 and AAC decoders (avdec_h264, avdec_aac).
depends=('webkit2gtk-4.1' 'gtk3' 'libsoup3' 'glib2' 'cairo' 'pango'
         'gdk-pixbuf2' 'at-spi2-core' 'hicolor-icon-theme' 'gcc-libs' 'glibc'
         'gst-plugins-base' 'gst-plugins-good' 'gst-libav'
         'bubblewrap' 'xdg-dbus-proxy')
optdepends=('xdg-utils: open sign-in in the default browser'
            'libnotify: desktop notification daemon client'
            'polkit: let a Fort manage this computer from the desktop'
            'sudo: approve the root commands of agents from the desktop')
# go: the version in go/scope/go.mod (check:aur-go-version), with the epoch of Arch's
# package. GOTOOLCHAIN=local below can't fetch a newer one.
makedepends=('go>=2:1.27.5' 'nodejs' 'pnpm' 'pkg-config')
# makepkg's default lto option adds -flto=auto to CFLAGS, which breaks the C code
# in Go packages.
options=('!lto')
# 0.21.0 repurposed /usr/bin/workfort (headless server -> desktop app).
install=workfort.install
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('42fdd0b56e81cd34d3ee2655f94ac51188045580400218ca7565d82804e777c5')

# User tool managers (mise) put shims ahead of /usr/bin, which would build with
# other versions, or fail on config files they don't trust. Build with the Arch
# makedepends.
_use_system_toolchain() {
    local dir path=/usr/bin
    local -a dirs
    IFS=: read -r -a dirs <<< "${PATH}"
    for dir in "${dirs[@]}"; do
        case "${dir}" in
            ''|/usr/bin|*/mise/shims|*/mise/shims/*|*/mise/installs|*/mise/installs/*) ;;
            *) path="${path}:${dir}" ;;
        esac
    done
    export PATH="${path}"
    unset GOROOT GOBIN GOFLAGS
    export GOPATH="${srcdir}/gopath" GOTOOLCHAIN=local
    export GOFLAGS=-modcacherw
}

prepare() {
    _use_system_toolchain
    cd "Scope-${pkgver}"

    # Remove mise.toml to avoid tool version conflicts
    rm -f mise.toml

    (cd go/scope && go mod download)
}

build() {
    _use_system_toolchain
    cd "Scope-${pkgver}"

    mkdir -p bin

    # The shell and WebKit's extensions, which both programs have inside.
    ./.mise/tasks/build/go-web

    local flags=(-trimpath -buildmode=pie -mod=readonly
        -ldflags "-linkmode=external -X main.version=v${pkgver} -X main.channel=aur")
    export CGO_CPPFLAGS="${CPPFLAGS}" CGO_CFLAGS="${CFLAGS}" CGO_LDFLAGS="${LDFLAGS}"
    # cgo is a must for the sudo approval service: it looks up accounts through the
    # system (NSS), and without cgo it refuses to look any up.
    export CGO_ENABLED=1
    (cd go/scope &&
        go build "${flags[@]}" -tags desktop,embed_web -o ../../bin/workfort ./cmd/scope-desktop &&
        go build "${flags[@]}" -tags embed_web -o ../../bin/workfort-server ./cmd/scope-server &&
        go build "${flags[@]}" -o ../../bin/ ./cmd/workfort-sudo-approver ./cmd/workfort-sudo-approve ./cmd/workfort-device)
}

package() {
    cd "Scope-${pkgver}"
    install -Dm755 bin/workfort "${pkgdir}/usr/bin/workfort"
    install -Dm755 bin/workfort-server "${pkgdir}/usr/bin/workfort-server"
    install -Dm644 packaging/linux/workfort.desktop \
        "${pkgdir}/usr/share/applications/workfort.desktop"
    # Opt-in background service: systemctl --user enable --now workfort
    install -Dm644 packaging/linux/workfort.service \
        "${pkgdir}/usr/lib/systemd/user/workfort.service"
    # Opt-in root service for sudo approvals, off until an admin configures it
    # and runs: sudo workfort-sudo-approver setup
    install -Dm755 bin/workfort-sudo-approver \
        "${pkgdir}/usr/bin/workfort-sudo-approver"
    install -Dm755 bin/workfort-sudo-approve \
        "${pkgdir}/usr/bin/workfort-sudo-approve"
    install -Dm644 packaging/sudo-approver/workfort-sudo-approver.service \
        "${pkgdir}/usr/lib/systemd/system/workfort-sudo-approver.service"
    install -Dm644 packaging/sudo-approver/sudo-approver.example.toml \
        "${pkgdir}/usr/share/doc/${pkgname}/sudo-approver.example.toml"
    install -Dm644 docs/sudo-approver.md \
        "${pkgdir}/usr/share/doc/${pkgname}/sudo-approver.md"
    # Off until somebody enrolls this computer in a Fort:
    # sudo workfort-device enroll
    install -Dm755 bin/workfort-device "${pkgdir}/usr/bin/workfort-device"
    install -Dm644 packaging/device/workfort-device.service \
        "${pkgdir}/usr/lib/systemd/system/workfort-device.service"
    install -Dm644 packaging/device/app.workfort.device.policy \
        "${pkgdir}/usr/share/polkit-1/actions/app.workfort.device.policy"
    install -Dm644 docs/workfort-device.md \
        "${pkgdir}/usr/share/doc/${pkgname}/workfort-device.md"
    local size src
    for size in 32 64 128 256 512; do
        case "${size}" in
            256) src=packaging/icons/128x128@2x.png ;;
            512) src=packaging/icons/icon.png ;;
            *)   src="packaging/icons/${size}x${size}.png" ;;
        esac
        install -Dm644 "${src}" \
            "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/workfort.png"
    done
    install -Dm644 LICENSE.md "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.md"
    install -Dm644 THIRD-PARTY-NOTICES.txt \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES.txt"
}

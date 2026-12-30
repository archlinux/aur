# Maintainer: Bingusfan360 <bingusfan360@proton.me>
#
# Native desktop control hub for the MOSS ecosystem (MOSS-v5 AI Chat & RSI
# Control Center, MossCraftProtocol QUIC/zstd tunnel, headless mcp-daemon, and
# local accelerating web proxy).

pkgname=moss-workstation
pkgver=0.3.0
pkgrel=1
pkgdesc="Native desktop control hub for the MOSS ecosystem — MOSS-v5 AI chat & RSI deck, MossCraftProtocol QUIC/zstd tunnel, mcp-daemon, and local web proxy."
arch=('x86_64' 'aarch64')
url="https://gitlab.com/Bingusfan360/moss-workstation"
license=('MIT')
depends=('glibc' 'gtk3' 'webkit2gtk-4.1' 'hicolor-icon-theme')
makedepends=('go' 'pkgconf')
optdepends=(
  'moss: local MahoragaOS agentic node backend'
  'moss-roots: multi-agent coordinator, QR pairing, and remote host wake/standby daemon'
  'moss-ai: local MOSS-v5 inference server and MOSS Studio GUI'
  'moss-ai-cli: terminal control deck for MOSS-v5'
  'moss-language: compile and run the native MOSS-BROWSER (browser/moss_browser.moss)'
  'moss-app: browser-based MOSS WebAssembly protocol cockpit'
  'sdl2: SDL2 runtime for MOSS-BROWSER'
)
options=('!lto' '!debug')
source=("$url/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz")
sha256sums=('bf9928875666d7ea275b49b640a9febe6d1f5404eb576514e57e7483ad96f80d')

build() {
  cd "${pkgname}-v${pkgver}"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"

  mkdir -p bin

  # Headless QUIC/zstd server & client daemon (pure Go, static/CGO-free).
  CGO_ENABLED=0 go build \
    -trimpath \
    -mod=readonly \
    -modcacherw \
    -ldflags "-s -w -X main.version=${pkgver}" \
    -o bin/mcp-daemon \
    ./cmd/mcp-daemon

  # Native GTK3 + WebKit2GTK desktop workstation (falls back cleanly to
  # browser-launch mode if MOSS_WORKSTATION_HEADLESS=1 or headers are absent).
  local _webview_cgo=0
  if [ "${MOSS_WORKSTATION_HEADLESS:-0}" != "1" ] && pkg-config --exists gtk+-3.0 webkit2gtk-4.1 2>/dev/null; then
    _webview_cgo=1
  fi

  if [ "${_webview_cgo}" = "1" ]; then
    CGO_ENABLED=1 go build \
      -buildmode=pie \
      -trimpath \
      -mod=readonly \
      -modcacherw \
      -ldflags "-linkmode=external -X main.version=${pkgver}" \
      -o bin/moss-workstation \
      ./cmd/moss-workstation
  else
    CGO_ENABLED=0 go build \
      -trimpath \
      -mod=readonly \
      -modcacherw \
      -ldflags "-s -w -X main.version=${pkgver}" \
      -o bin/moss-workstation \
      ./cmd/moss-workstation
  fi
}

check() {
  cd "${pkgname}-v${pkgver}"
  go test ./... -count=1
}

package() {
  cd "${pkgname}-v${pkgver}"

  install -Dm755 bin/moss-workstation "$pkgdir/usr/bin/moss-workstation"
  install -Dm755 bin/mcp-daemon "$pkgdir/usr/bin/mcp-daemon"
  install -Dm644 packaging/moss-workstation.desktop \
    "$pkgdir/usr/share/applications/moss-workstation.desktop"
  install -Dm644 cmd/moss-workstation/assets/icon.svg \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/moss-workstation.svg"
  install -Dm644 cmd/moss-workstation/assets/icon.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/moss-workstation.png"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  if [ -f LICENSE ]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
}

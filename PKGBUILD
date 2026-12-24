# Maintainer: xxnuo <alexcheery5@gmail.com>
# Contributor: w
# Gemini uses the system Electron runtime. The upstream application stays proprietary.
pkgname=gemini-desktop-linux-git
_pkgname=gemini-desktop-linux
_upstream_ver=1.28.7
pkgver=1.28.7.3.r0.ga4c8658
pkgrel=1
pkgdesc='Unofficial Linux port of the official Google Gemini desktop app (git version)'
arch=('x86_64')
url='https://github.com/xxnuo/gemini-desktop-linux'
license=('LicenseRef-proprietary' 'MIT')
depends=('electron44' 'at-spi2-core' 'glib2' 'glibc' 'libgcc' 'bash' 'xdg-utils' 'hicolor-icon-theme')
makedepends=('7zip' 'asar' 'ast-grep' 'cargo' 'git' 'go' 'nodejs')
optdepends=(
  'bubblewrap: sandboxed local command execution'
  'xdg-desktop-portal: global shortcuts, screen sharing, and Wayland computer control'
  'pipewire: screen sharing and Wayland computer control'
  'gstreamer: Wayland screen sharing and computer control'
  'python: Wayland screen sharing and Tasks Python tool'
  'python-gobject: Wayland screen sharing'
  'gst-plugin-pipewire: Wayland screen sharing'
  'gst-plugins-base: Wayland screen sharing'
  'gst-plugins-good: PNG/JPEG encoding for Wayland screen sharing and computer control'
  'libappindicator: tray icon support'
)
provides=('gemini-desktop-linux' 'gemini-desktop')
conflicts=('gemini-desktop-linux' 'gemini-desktop' 'gemini-desktop-bin')
options=('!lto')
source=(
  "Gemini-${_upstream_ver}.crx3::https://dl.google.com/release2/Google%20DeepMind/lufid2vjwvnatiu4kxkng4jzlu_${_upstream_ver}/-533dd80c-942a-4464-b6a9-2e59428d784e-_${_upstream_ver}_all_adfph33cte224sg7xikejoc2co2q.crx3"
  "${_pkgname}::git+https://github.com/xxnuo/gemini-desktop-linux.git"
)
noextract=("Gemini-${_upstream_ver}.crx3")
sha256sums=('deac3613ca25dd441b3bf1beae9d03f8a744c233c4cbca24c2805a0699d9f87f'
            'SKIP')

pkgver() {
  cd "${srcdir}/${_pkgname}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  local _src="${srcdir}/${_pkgname}/gemini-desktop-bin"

  rm -rf "${srcdir}/installer" "${srcdir}/payload" "${srcdir}/app"
  7z x -y "${srcdir}/Gemini-${_upstream_ver}.crx3" "-o${srcdir}/installer" \
    "GeminiSetup-teamfood-${_upstream_ver}_uncompressed.exe" >/dev/null
  7z x -y "${srcdir}/installer/GeminiSetup-teamfood-${_upstream_ver}_uncompressed.exe" "-o${srcdir}/payload" \
    "app-${_upstream_ver}/resources/*" "app-${_upstream_ver}/GEMINI_BUILD_INFO.txt" >/dev/null
  asar extract "${srcdir}/payload/app-${_upstream_ver}/resources/app.asar" "${srcdir}/app"
  rm -f "${srcdir}/app/src/gemini_native.node" "${srcdir}/app/assets/icon.ico"

  GEMINI_PKGVER="${_upstream_ver}" node "${_src}/prepare.cjs" "${srcdir}/app" "${_src}/linux-patches.json"
  install -Dm644 "${_src}/linux.cjs" "${srcdir}/app/src/linux.cjs"
  install -Dm644 "${_src}/linux-capture.cjs" "${srcdir}/app/src/linux-capture.cjs"
  install -Dm644 "${_src}/linux-capture.py" "${srcdir}/app/src/linux-capture.py"
  install -Dm644 "${_src}/linux-auth.cjs" "${srcdir}/app/src/linux-auth.cjs"
  install -Dm644 "${_src}/linux-userscripts.cjs" "${srcdir}/app/src/linux-userscripts.cjs"
  install -Dm644 "${_src}/linux-settings-userscripts.js" "${srcdir}/app/src/settings/linux-settings-userscripts.js"
  install -Dm644 "${_src}/linux-whats-new.cjs" "${srcdir}/app/src/linux-whats-new.cjs"
  install -Dm644 "${_src}/release-notes.json" "${srcdir}/app/release-notes.json"
  for _wn_file in "${_src}/whats_new/"*; do
    [[ -f "$_wn_file" ]] || continue
    install -Dm644 "$_wn_file" "${srcdir}/app/src/whats_new/$(basename "$_wn_file")"
  done
  for _builtin in "${srcdir}/${_pkgname}/userscripts/"*.js; do
    [[ -f "$_builtin" ]] || continue
    install -Dm644 "$_builtin" "${srcdir}/app/userscripts/$(basename "$_builtin")"
  done

  cargo fetch --locked --manifest-path "${_src}/Cargo.toml" --target "${CARCH}-unknown-linux-gnu"

  (
    cd "${_src}/connector"
    GOMODCACHE="${srcdir}/go-mod" go mod download
  )
}

build() {
  local _src="${srcdir}/${_pkgname}/gemini-desktop-bin"

  cargo build --release --locked --offline \
    --manifest-path "${_src}/Cargo.toml" \
    --target "${CARCH}-unknown-linux-gnu" \
    --target-dir "${srcdir}/target"
  install -Dm755 "${srcdir}/target/${CARCH}-unknown-linux-gnu/release/libgemini_native.so" \
    "${srcdir}/app/src/gemini_native.node"

  (
    cd "${_src}/connector"
    CGO_ENABLED=0 GOPROXY=off GOCACHE="${srcdir}/go-cache" GOMODCACHE="${srcdir}/go-mod" \
      go build -trimpath -ldflags="-s -w" -o "${srcdir}/app/gemini-connector" ./cmd/gemini-connector
  )
}

check() {
  local _src="${srcdir}/${_pkgname}/gemini-desktop-bin"

  node --check "${srcdir}/app/src/main.js"
  node --check "${srcdir}/app/src/linux.cjs"
  node --check "${srcdir}/app/src/linux-capture.cjs"
  node --check "${srcdir}/app/src/linux-auth.cjs"
  node --check "${srcdir}/app/src/linux-userscripts.cjs"
  node --check "${srcdir}/app/src/settings/linux-settings-userscripts.js"
  node --check "${srcdir}/app/src/linux-whats-new.cjs"
  node --check "${srcdir}/app/src/whats_new/whats_new.js"
  node --check "${srcdir}/app/src/whats_new/whats_new_preload.js"
  node -e 'JSON.parse(require("node:fs").readFileSync(process.argv[1], "utf8"))' "${srcdir}/app/release-notes.json"
  for _builtin in "${srcdir}/app/userscripts/"*.js; do
    [[ -f "$_builtin" ]] || continue
    node --check "$_builtin"
  done
  (
    cd "${_src}/connector"
    CGO_ENABLED=0 GOPROXY=off GOCACHE="${srcdir}/go-cache" GOMODCACHE="${srcdir}/go-mod" go test ./...
  )
}

package() {
  local _src="${srcdir}/${_pkgname}/gemini-desktop-bin"

  install -d "${pkgdir}/usr/lib/gemini-desktop"
  cp -a "${srcdir}/app/." "${pkgdir}/usr/lib/gemini-desktop/"
  install -Dm755 "${_src}/gemini-desktop" "${pkgdir}/usr/bin/gemini-desktop"
  install -Dm644 "${_src}/com.google.Gemini.desktop" "${pkgdir}/usr/share/applications/com.google.Gemini.desktop"
  install -Dm644 "${srcdir}/app/assets/icon.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/gemini-desktop.png"
  install -Dm644 "${_src}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${_src}/UPSTREAM-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/UPSTREAM-NOTICE"
  install -Dm644 "${srcdir}/${_pkgname}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}

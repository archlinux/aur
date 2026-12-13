# Maintainer: kappy <kappy777@proton.me>
# Builds the latest git commit from source; see kappastream-bin for the prebuilt release.

_pkgname=kappastream
_repo="https://github.com/kappy7777/kappastream"

pkgname=${_pkgname}-git
pkgver=1.3.0.r21.g61e4e58
pkgrel=1
pkgdesc="A lightweight, anonymous Twitch viewer (live stream, chat, favorites) for Linux"
arch=('x86_64')
url="${_repo}"
license=('GPL-3.0-only')
depends=(
  'streamlink'  # resolves the stream URLs
  'webkit2gtk-4.1'
  'gtk3'
  # WebKitGTK needs these for H.264/AAC decoding and audio output
  'gst-libav'
  'gst-plugins-base'
  'gst-plugins-good'
  'mpv'  # the binary links libmpv
  # dlopened at runtime by the tray icon, so makepkg cannot auto-detect it
  'libayatana-appindicator'
  'hicolor-icon-theme'
)
makedepends=(
  'cargo'
  'nodejs'
  'npm'
  'git'
  'cmake'  # aws-lc-sys falls back to a CMake build
  'perl'   # AWS-LC code generators
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
# With makepkg's LTO, aws-lc-sys emits GCC LTO objects that rustc's lld linker cannot read
options=('!lto')
source=("kappastream::git+${_repo}")
sha256sums=('SKIP')

pkgver() {
  cd "${_pkgname}"
  # v<ver>-<n>-g<hash> from git describe becomes <ver>.r<n>.g<hash>; commit count if no tag
  git describe --long --tags 2>/dev/null \
    | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' \
    || printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="${srcdir}/.cargo-home"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')" \
    --manifest-path src-tauri/Cargo.toml
  npm ci --no-audit --no-fund
}

build() {
  cd "${_pkgname}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_HOME="${srcdir}/.cargo-home"
  # Always build the bundled AWS-LC instead of auto-detecting a system install
  export AWS_LC_SYS_USE_SYSTEM=0

  npm run build

  cd src-tauri
  # --no-default-features: no in-app updater (pacman owns updates); mpv-embed is re-enabled.
  # tauri/custom-protocol is needed because we build with cargo instead of `tauri build`.
  cargo build --release --frozen --no-default-features --features "mpv-embed,tauri/custom-protocol"
}

package() {
  cd "${_pkgname}"

  # Binary in /usr/lib, thin launcher in /usr/bin; the NVIDIA Wayland fix lives in the binary.
  install -Dm755 "src-tauri/target/release/${_pkgname}" \
    "${pkgdir}/usr/lib/${_pkgname}/${_pkgname}"
  install -Dm755 "packaging/shared/${_pkgname}.sh" \
    "${pkgdir}/usr/bin/${_pkgname}"

  # Icons; the name matches the desktop file's Icon=.
  install -Dm644 "src-tauri/icons/32x32.png" \
    "${pkgdir}/usr/share/icons/hicolor/32x32/apps/${_pkgname}.png"
  install -Dm644 "src-tauri/icons/64x64.png" \
    "${pkgdir}/usr/share/icons/hicolor/64x64/apps/${_pkgname}.png"
  install -Dm644 "src-tauri/icons/128x128.png" \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/${_pkgname}.png"
  install -Dm644 "src-tauri/icons/128x128@2x.png" \
    "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  install -Dm644 "src-tauri/icons/icon.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"

  # Desktop entry + AppStream metainfo.
  install -Dm644 "packaging/shared/${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "packaging/shared/io.github.kappy7777.kappastream.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/io.github.kappy7777.kappastream.metainfo.xml"

  install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

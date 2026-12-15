# Maintainer: hanami117 <140802113+hanami117 at users dot noreply dot github dot com>
#
# The AUR package `hasami`, built from the release's source tarball. It uses Arch's FFmpeg and
# mpv (libmpv), not the copies inside the AppImage.
# Filled in at release time by the release workflow (job `pkg`), or by hand:
#   - pkgver        the release version, without the v
#   - _build        the upstream build number (the BUILD file; 1 for a new version)
#   - sha256sums    the tarball's checksum (hasami-<release>.tar.gz.sha256 on the release)
#   - pkgrel        1 for a new version; one more for a change to this PKGBUILD only, or for a new
#                   upstream build of the same version
# Then: makepkg --printsrcinfo > .SRCINFO, test (makepkg -si, namcap), and push PKGBUILD +
# .SRCINFO to ssh://aur@aur.archlinux.org/hasami.git.
#
# Layout: /usr/bin/hasami and /usr/bin/hsm; the desktop entry, icons, AppStream metainfo and the
# .hasami file type under /usr/share; the licence and notices in /usr/share/licenses/hasami.
# The app sees it runs from /usr: its update notice says "update it with your package manager"
# and never offers a download (core/src/update.rs, install_kind).

pkgname=hasami
pkgver=0.1.0
# The upstream build: 1 is tag v<version>, a rebuild of the same version is v<version>-<build>.
_build=1
if ((_build > 1)); then _rel=$pkgver-$_build; else _rel=$pkgver; fi
pkgrel=1
pkgdesc='Make clips, WebMs and GIFs from any video, and convert whole videos (GPU app)'
arch=('x86_64')
url='https://github.com/hanami117/hasami'
license=('GPL-3.0-or-later')
# Run time. The app (Rune/winit/wgpu) loads Vulkan, xkbcommon and the Wayland and X11 client
# libraries with dlopen, and libmpv too, so namcap cannot see them: they are listed by hand.
# ffmpeg and ffprobe are run as programs; curl reads 4chan's limits, Reddit links and the update
# check.
depends=(
  'curl'
  'ffmpeg'
  'libgcc'
  'glibc'
  'hicolor-icon-theme'
  'libx11'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11' # winit's X11 backend dlopens libxkbcommon-x11.so.0 and panics without it
  'libxrandr'
  'mpv'              # libmpv.so.2, the preview
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'vulkan-driver: GPU drawing (vulkan-radeon, vulkan-intel or nvidia-utils)'
  'yt-dlp: download links'
  'gifski: best-quality GIFs'
  'xdg-utils: open links and folders'
)
makedepends=('cargo' 'git' 'pkgconf')
# No debug package: makepkg's debuginfo=2 with the release profile's codegen-units=1 needs over
# 8 GB of memory for Rune's crate alone.
options=('!lto' '!debug')
source=("$pkgname-$_rel.tar.gz::https://github.com/hanami117/hasami/releases/download/v$_rel/hasami-$_rel.tar.gz")
# Keep this line alone: the release workflow rewrites exactly `sha256sums=('...')`.
sha256sums=('83ba81c4b3d3532a2bf743b3f72491d3fd857e78f5fae37b763e87bcdf7d5c91')

prepare() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # Rune is a git dependency (pinned in Cargo.lock): fetched here, the build is offline.
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p hasami -p hasami-ctl
}

check() {
  cd "$pkgname-$pkgver"
  export RUSTUP_TOOLCHAIN=stable
  # Quick and offline: the version line and the core's unit tests (the full suite renders and
  # encodes media for minutes).
  ./target/release/hasami --version
  cargo test --frozen --release -p hasami-core --lib
}

package() {
  cd "$pkgname-$pkgver"
  local id=io.github.hanami117.hasami
  install -Dm755 target/release/hasami "$pkgdir/usr/bin/hasami"
  install -Dm755 target/release/hsm "$pkgdir/usr/bin/hsm"
  install -Dm644 "packaging/$id.desktop" "$pkgdir/usr/share/applications/$id.desktop"
  install -Dm644 "packaging/$id.metainfo.xml" "$pkgdir/usr/share/metainfo/$id.metainfo.xml"
  install -Dm644 "packaging/$id.xml" "$pkgdir/usr/share/mime/packages/$id.xml"
  local icon size
  for icon in assets/icons/hicolor/*/apps/$id.png; do
    size=$(basename "$(dirname "$(dirname "$icon")")")
    install -Dm644 "$icon" "$pkgdir/usr/share/icons/hicolor/$size/apps/$id.png"
  done
  install -Dm644 "assets/icons/$id.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$id.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}

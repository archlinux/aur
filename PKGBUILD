# Maintainer: Ly-sec
# SPDX-License-Identifier: 0BSD

pkgname=cressida
pkgver=0.6.1
pkgrel=1
pkgdesc='Unofficial native Discord client for Wayland'
arch=('x86_64')
url='https://github.com/Ly-sec/Cressida'
license=('MIT' 'Apache-2.0' 'BSD-2-Clause')
depends=(
  'ca-certificates'
  'cairo'
  'curl>=8.16'
  'ffmpeg'
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'harfbuzz'
  'hicolor-icon-theme'
  'hunspell'
  'libgcc'
  'libglvnd'
  'libjxl'
  'libpipewire'
  'libpulse'
  'librsvg'
  'libsecret'
  'libsodium'
  'libstdc++'
  'libwebp'
  'libxkbcommon'
  'md4c'
  'noto-fonts-emoji'
  'openssl'
  'opus'
  'pango'
  'qrencode'
  'rlottie'
  'shared-mime-info'
  'tomlplusplus'
  'wayland'
  'xdg-utils'
  'zstd'
)
makedepends=('meson' 'ninja' 'nlohmann-json' 'python' 'stb' 'wayland-protocols')
optdepends=(
  'org.freedesktop.secrets: remember sign-in using a desktop keyring'
  'pipewire: screen sharing'
  'pulse-native-provider: voice and audio playback'
  'xdg-desktop-portal: screen sharing and file selection'
)
options=('!debug')
source=("$url/releases/download/v$pkgver/$pkgname-$pkgver.tar.xz")
sha256sums=('31bc5954e196b919c303907e71eacc19a4611fb377c1815e8982e62fabbf65ab')

build() {
  # Keep the packaging repository's revision out of the release binary.
  export GIT_CEILING_DIRECTORIES="$srcdir"
  arch-meson "$pkgname-$pkgver" build \
    -Db_ndebug=true \
    -Dtests=disabled \
    -Demoji_font=/usr/share/fonts/noto/NotoColorEmoji.ttf
  meson compile -C build
}

check() {
  python "$pkgname-$pkgver/tests/client_version_test.py" build/cressida "$pkgname-$pkgver/VERSION" build/cressida_git_revision.h
  python "$pkgname-$pkgver/tests/installation_test.py" build "$pkgname-$pkgver" meson readelf
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}

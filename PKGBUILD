# Maintainer: Ly-sec
# SPDX-License-Identifier: 0BSD

pkgname=cressida-git
pkgver=0.6.1.r1.g132bd8da7b3b
pkgrel=1
pkgdesc='Unofficial native Discord client for Wayland (development version)'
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
makedepends=('git' 'meson' 'ninja' 'nlohmann-json' 'python' 'stb' 'wayland-protocols')
optdepends=(
  'org.freedesktop.secrets: remember sign-in using a desktop keyring'
  'pipewire: screen sharing'
  'pulse-native-provider: voice and audio playback'
  'xdg-desktop-portal: screen sharing and file selection'
)
provides=("cressida=$pkgver")
conflicts=('cressida')
options=('!debug')
source=("cressida::git+$url.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  git -C cressida describe --tags --long --match 'v[0-9]*' --abbrev=12 |
    sed -E 's/^v//; s/-([0-9]+)-g([0-9a-f]+)$/.r\1.g\2/; s/-/./g'
}

build() {
  arch-meson cressida build \
    -Db_ndebug=true \
    -Dtests=disabled \
    -Demoji_font=/usr/share/fonts/noto/NotoColorEmoji.ttf
  meson compile -C build
}

check() {
  python cressida/tests/client_version_test.py build/cressida cressida/VERSION build/cressida_git_revision.h
  python cressida/tests/installation_test.py build cressida meson readelf
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
  mv "$pkgdir/usr/share/licenses/cressida" "$pkgdir/usr/share/licenses/$pkgname"
}

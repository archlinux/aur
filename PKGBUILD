# Maintainer: Sivasubramanian Ramanathan <sivasub987@gmail.com>

pkgname=learnharness-bin
pkgver=0.9.2
pkgrel=1
pkgdesc="Agent harness for adaptive teaching, practice, and a knowledge graph"
arch=('x86_64')
url="https://github.com/amosblomqvist/learnharness"
license=('AGPL-3.0-only')
makedepends=('asar')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'glib2'
  'glibc'
  'gtk3'
  'libcups'
  'libgcc'
  'libnotify'
  'libsecret'
  'libstdc++'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'libxss'
  'libxtst'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
  'util-linux-libs'
  'xdg-utils'
)
provides=('learnharness')
conflicts=('learnharness')
optdepends=('python: read the bundled learning-data skill from a shell')
options=('!strip' '!debug')
source=(
  "learnharness-${pkgver}.svg::https://raw.githubusercontent.com/amosblomqvist/learnharness/v${pkgver}/build/icon-flat.svg"
  'disable-auto-update.patch'
  "LICENSE-AGPL-3.0::https://raw.githubusercontent.com/amosblomqvist/learnharness/v${pkgver}/LICENSE"
)
source_x86_64=("learnharness-${pkgver}.deb::https://github.com/amosblomqvist/learnharness/releases/download/v${pkgver}/LearnHarness-${pkgver}-amd64.deb")
sha256sums=(
  '6cf253fe5b5dcc88329faa24391249b996518ed6ba394980da945981b2981927'
  '0382ce601f83691cc1cb922ecadd4985eceb8fd382de1d11902d911cacd1b98c'
  '0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0'
)
sha256sums_x86_64=('412d32bde20d80b861aaeaccbfa02d143f032e6ce63a30d234b2184f5c10b66c')

package() {
  local resources="${pkgdir}/opt/LearnHarness/resources"
  local standalone="${resources}/server/standalone"
  local asar_tree="${srcdir}/app-asar"

  bsdtar -xf "${srcdir}/learnharness-${pkgver}.deb" data.tar.xz
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  # Arch is glibc-only; drop any bundled musl build (upstream shipped it in
  # 0.3.7 and removed it in 0.4.1, so this stays as a guard).
  rm -rf \
    "${standalone}/node_modules/@img/sharp-linuxmusl-x64" \
    "${standalone}/node_modules/@img/sharp-libvips-linuxmusl-x64"

  # Electron locales ship intact on purpose: they are only ~1.9 MB compressed,
  # and Chromium's own UI (context menus, dialogs, PDF viewer) follows the user's
  # language. Never prune them -- a missing en-US.pak is a hard startup failure.

  # Pacman owns upgrades. Patch the shell so it does not download or attempt to
  # install upstream Debian packages, then remove the now-unused update feed.
  rm -rf "${asar_tree}" "${srcdir}/app.asar"
  asar extract "${resources}/app.asar" "${asar_tree}"
  patch -d "${asar_tree}" -Np1 < "${srcdir}/disable-auto-update.patch"
  asar pack "${asar_tree}" "${srcdir}/app.asar"
  install -m644 "${srcdir}/app.asar" "${resources}/app.asar"
  rm -rf "${asar_tree}" "${srcdir}/app.asar"
  rm -f "${resources}/app-update.yml"

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/LearnHarness/learnharness "${pkgdir}/usr/bin/learnharness"

  sed -i 's|^Exec=/opt/LearnHarness/learnharness|Exec=/usr/bin/learnharness|' \
    "${pkgdir}/usr/share/applications/learnharness.desktop"
  install -Dm644 "${srcdir}/learnharness-${pkgver}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/learnharness.svg"

  # Up to 0.7.0 the AGPL text shipped inside the standalone server payload;
  # 0.9.x dropped it, so the license now comes from the pinned upstream copy.
  install -Dm644 "${srcdir}/LICENSE-AGPL-3.0" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

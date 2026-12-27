# Maintainer: Ahryman40k
#
# Builds the application from the repository's default branch. The same
# pipeline as the release (installers/AGENTS.md), minus the bundler.
pkgname=moodlight-git
pkgver=r0
pkgrel=1
pkgdesc='RGB lighting for Razer peripherals on Linux, over OpenRazer (development version)'
arch=('x86_64')
url='https://github.com/the-boring-code-factory/moodlight'
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator')
makedepends=('git' 'cargo' 'nodejs' 'pnpm')
optdepends=(
  'openrazer-daemon: drive Razer devices (add yourself to the plugdev group)'
  'gnome-shell-extension-appindicator: the tray icon on GNOME'
)
provides=('moodlight')
conflicts=('moodlight' 'moodlight-bin')
options=('!lto' '!debug')
source=("moodlight::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd moodlight
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd moodlight
  export CI=true NX_DAEMON=false NX_NO_CLOUD=true
  # --ignore-scripts: the postinstall fetches Playwright's Chromium for the
  # Storybook tests, which a package build has no use for.
  pnpm install --frozen-lockfile --ignore-scripts
  cd apps/synapse/src-tauri
  # beforeBuildCommand builds the Angular frontend first.
  CARGO_TARGET_DIR=target pnpm exec tauri build --ci --no-bundle
}

package() {
  cd moodlight
  local tauri=apps/synapse/src-tauri
  install -Dm755 "${tauri}/target/release/moodlight" "${pkgdir}/usr/bin/moodlight"
  sed -e '/{{[#/]if/d' \
    -e 's/{{comment}}/RGB lighting for Razer peripherals on Linux/' \
    -e 's/{{exec}}/moodlight/g' \
    -e 's/{{icon}}/moodlight/' \
    -e 's/{{categories}}/Utility;/' \
    installers/linux/moodlight.desktop |
    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/moodlight.desktop"
  install -Dm644 "${tauri}/icons/32x32.png" "${pkgdir}/usr/share/icons/hicolor/32x32/apps/moodlight.png"
  install -Dm644 "${tauri}/icons/128x128.png" "${pkgdir}/usr/share/icons/hicolor/128x128/apps/moodlight.png"
  install -Dm644 "${tauri}/icons/128x128@2x.png" "${pkgdir}/usr/share/icons/hicolor/256x256/apps/moodlight.png"
}

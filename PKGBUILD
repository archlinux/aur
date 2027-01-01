# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=opencode-desktop-bin
pkgver=2.7.0
pkgrel=2
pkgdesc="OpenCode desktop client"
arch=('x86_64' 'aarch64')
url="https://opencode.ai"
license=('MIT')
provides=('opencode-desktop')
conflicts=('opencode-desktop')
# Runtime set mirrors the libraries upstream declares for the bundled browser
# engine, mapped from the deb's Debian package names to their Arch owners.
depends=('glibc' 'alsa-lib' 'fontconfig' 'libxkbcommon' 'wayland'
         'libx11' 'nss' 'nspr' 'at-spi2-core' 'libcups' 'libdrm' 'dbus'
         'libxcomposite' 'libxdamage' 'libxfixes' 'libxrandr' 'mesa' 'pango'
         'cairo' 'hicolor-icon-theme' 'ripgrep')
optdepends=('libpulse: audio playback'
            'xdg-utils: open links in the browser'
            'vulkan-icd-loader: Vulkan rendering')
# Both payload binaries are prebuilt. makepkg's strip rewrites the ELF container
# even when there is nothing left to remove, and the CLI is a Bun standalone
# whose JavaScript bundle lives in trailing data no section table describes, so
# stripping it leaves a bare runtime.
options=('!strip' '!debug')

latestver() {
  curl -fsSL https://opencode.ai/update/api/latest/desktop/opencode | jq -r '.version'
}

source_x86_64=("opencode-desktop-${pkgver}-linux-amd64.deb::https://opencode.ai/files/bin/${pkgver}/opencode-desktop-linux-amd64.deb")
source_aarch64=("opencode-desktop-${pkgver}-linux-arm64.deb::https://opencode.ai/files/bin/${pkgver}/opencode-desktop-linux-arm64.deb")
sha256sums_x86_64=('91dabb70d54d4887b5c7f693d7dcdf5ecae32eb41dcb1ee5bc9e5fbbcd4bfc77')
sha256sums_aarch64=('665905a35e84307d78c10a4394229742fde87798d0ad07b03d7063121d724573')

package() {
  local _debarch=amd64
  [[ "${CARCH}" == aarch64 ]] && _debarch=arm64
  bsdtar -xf "${srcdir}/opencode-desktop-${pkgver}-linux-${_debarch}.deb" data.tar.xz
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  # The deb installs the desktop shell at /usr/bin/opencode, a path the official
  # opencode CLI package owns; shipping it would conflict with that package and
  # shadow its CLI. The shell takes its own name, and the bundled CLI stays at
  # upstream's /usr/share/opencode/opencode-cli.
  mv "${pkgdir}/usr/bin/opencode" "${pkgdir}/usr/bin/opencode-desktop"
  ln -sfn ../../usr/bin/opencode-desktop "${pkgdir}/opt/OpenCode/ai.opencode"

  # The shell derives its data directory from its own filename
  # (<prefix>/share/<basename>), so under the renamed binary it looks in
  # /usr/share/opencode-desktop and, finding no i18n catalogs there, falls back
  # to English. Point that name at the upstream tree.
  ln -sfn opencode "${pkgdir}/usr/share/opencode-desktop"

  sed -i 's|^Exec=/usr/bin/opencode |Exec=opencode-desktop |' \
    "${pkgdir}"/usr/share/applications/*.desktop

  install -Dm644 "${pkgdir}/usr/share/doc/opencode/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/usr/share/doc/opencode/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  rm -rf "${pkgdir}/usr/share/doc"
}

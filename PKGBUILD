# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=opencode-desktop-bin
pkgver=2.6.4
pkgrel=1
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
sha256sums_x86_64=('a78c13757363e961c85a11ca5550fae7ded5f4aa62de9b7a8b9ec9a910b2c011')
sha256sums_aarch64=('d2e7e55e8e39985de0b405662ef96ed9b7711270a8bd694ab4914425b9079dc6')

package() {
  local _debarch=amd64
  [[ "${CARCH}" == aarch64 ]] && _debarch=arm64
  bsdtar -xf "${srcdir}/opencode-desktop-${pkgver}-linux-${_debarch}.deb" data.tar.xz
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  # The deb installs the desktop shell at /usr/bin/opencode, a path the official
  # opencode CLI package owns; shipping it would conflict with that package and
  # shadow its CLI. The shell takes its own name, and the bundled CLI stays at
  # upstream's /usr/share/opencode/opencode-cli, which is where the shell looks
  # for it.
  mv "${pkgdir}/usr/bin/opencode" "${pkgdir}/usr/bin/opencode-desktop"
  ln -sfn ../../usr/bin/opencode-desktop "${pkgdir}/opt/OpenCode/ai.opencode"

  sed -i 's|^Exec=/usr/bin/opencode |Exec=opencode-desktop |' \
    "${pkgdir}"/usr/share/applications/*.desktop

  install -Dm644 "${pkgdir}/usr/share/doc/opencode/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${pkgdir}/usr/share/doc/opencode/THIRD_PARTY_NOTICES.md" \
    "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
  rm -rf "${pkgdir}/usr/share/doc"
}

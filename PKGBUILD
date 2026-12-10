# Maintainer: lzsnyy <710080675@qq.com>
#
# Binary repack of the official Croli Linux deb.
#
# Croli ships a self-contained Electron application under /opt/Croli together
# with its own icons and desktop entry. The deb is used verbatim (its layout,
# native libraries and $ORIGIN RUNPATHs are left untouched), and only the
# desktop Exec is routed through /usr/bin/croli so the package can set the
# Wayland flags and the correct app id.
#
# Upstream has no public license text: treat it as proprietary.

pkgname=croli-bin
pkgver=0.0.22
pkgrel=1
pkgdesc='Croli — multi-agent AI coding workspace (official Linux build)'
arch=('x86_64' 'aarch64')
url='https://croli.net/'
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'dbus'
  'gcc-libs'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'icu'
  'libnotify'
  'libsecret'
  'libxss'
  'libxtst'
  'mesa'
  'nss'
  'openssl'
  'util-linux-libs'
  'xdg-utils'
)
optdepends=('libappindicator-gtk3: tray icon support')
makedepends=('libarchive')
provides=('croli')
conflicts=('croli')
options=('!strip' '!debug')

source=('croli.sh' 'croli.desktop')
source_x86_64=("croli_${pkgver}_amd64.deb::https://download.croli.net/release/croli_${pkgver}_amd64.deb")
source_aarch64=("croli_${pkgver}_arm64.deb::https://download.croli.net/release/croli_${pkgver}_arm64.deb")
noextract=(
  "croli_${pkgver}_amd64.deb"
  "croli_${pkgver}_arm64.deb"
)
sha256sums=(
  '6a9432fe506c953c98d139e7879c89139f77b0ad5fb9ec962d4cb66c229d414f'
  '57a612252295d664aabf0ff1a367b77f0fb27ce0b51dff78df0e668878c7a444'
)
sha256sums_x86_64=('5faa32091270082e51229b0f9336a3ae4a4f4d8da2a96376390a0181f12853ed')
sha256sums_aarch64=('ebc3a6e1e3b1d25950bcc7b419918c9b6802f41039fcd7556dea3f63aec8cca0')

build() {
  local deb
  case "${CARCH}" in
    x86_64) deb="croli_${pkgver}_amd64.deb" ;;
    aarch64) deb="croli_${pkgver}_arm64.deb" ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  rm -rf "${srcdir}/extract"
  install -dm755 "${srcdir}/extract"
  bsdtar -xf "${srcdir}/${deb}" -C "${srcdir}/extract"
  bsdtar -xf "${srcdir}/extract/data.tar.xz" -C "${srcdir}/extract"
}

package() {
  install -dm755 "${pkgdir}/opt"
  cp -a "${srcdir}/extract/opt/Croli" "${pkgdir}/opt/Croli"

  install -dm755 "${pkgdir}/usr/share/icons/hicolor"
  cp -a "${srcdir}/extract/usr/share/icons/hicolor/." \
    "${pkgdir}/usr/share/icons/hicolor/"

  install -Dm644 "${srcdir}/croli.desktop" \
    "${pkgdir}/usr/share/applications/croli.desktop"
  install -Dm755 "${srcdir}/croli.sh" "${pkgdir}/usr/bin/croli"
}

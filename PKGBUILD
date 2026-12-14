# Maintainer: czyt <czytcn@gmail.com>

pkgname=mygo-music-bin
pkgver=0.1.27
pkgrel=1
pkgdesc="A native music player you extend with plugins"
arch=('x86_64' 'aarch64')
url="https://github.com/egoist/mygo-music"
license=('AGPL-3.0-only')
depends=('alsa-lib' 'gtk3' 'libpulse' 'webkit2gtk-4.1')
optdepends=(
  'libayatana-appindicator: system tray icon'
  'libsecret: store account credentials in the system keyring'
  'gtk-layer-shell: Wayland layer-shell panels (mini player)'
)
provides=('mygo-music')
conflicts=('mygo-music')
options=('!strip' '!debug')

_deb_x86_64="mygo-music_${pkgver}_amd64.deb"
_deb_aarch64="mygo-music_${pkgver}_arm64.deb"
source=("LICENSE::${url}/raw/v${pkgver}/LICENSE")
sha256sums=('0d96a4ff68ad6d4b6f1f30f713b18d5184912ba8dd389f86aa7710db079abcb0')
sha256sums_x86_64=('35c3b0e7f8f001c6d79ef4f3e116d51e9fa81f0e934f69bb4c8eeaeb9513c7e3')
sha256sums_aarch64=('68b65fccc72c351a39064a4de8b1df1be8c04059f244621d30c98c0bb421f616')
source_x86_64=("${_deb_x86_64}::${url}/releases/download/v${pkgver}/${_deb_x86_64}")
source_aarch64=("${_deb_aarch64}::${url}/releases/download/v${pkgver}/${_deb_aarch64}")
noextract=("${_deb_x86_64}" "${_deb_aarch64}")

package() {
  local _deb_var="_deb_${CARCH}"
  local _deb="${!_deb_var}"
  local _data_archive
  _data_archive=$(bsdtar -tf "${srcdir}/${_deb}" | awk '/^data\.tar(\.|$)/ { print; exit }')
  [[ -n "$_data_archive" ]] || return 1
  bsdtar -xOf "${srcdir}/${_deb}" "$_data_archive" |
    bsdtar --no-same-owner -xf - -C "${pkgdir}" || return 1

  install -d "${pkgdir}/usr/bin"
  ln -s /opt/mygo-music/mygo-music "${pkgdir}/usr/bin/mygo-music"

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  chmod -R u=rwX,go=rX "${pkgdir}/opt/mygo-music"
}

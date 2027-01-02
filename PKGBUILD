# Maintainer: Stefanie Jane <stef@hyperbliss.tech>

# The official build, with accounts and Remote. hypercolor-bin is the
# open-source build. This repackages the official Debian package, whose
# files stay byte for byte as they are: each person's first start checks
# them and sets up that person's own installation.
pkgname=hypercolor-official-bin
pkgver=0.13.2
pkgrel=1
pkgdesc='RGB lighting engine, official build with accounts and Remote'
arch=('x86_64' 'aarch64')
url='https://hypercolor.lighting'
license=('LicenseRef-Hypercolor' 'Apache-2.0')
depends=(
  'alsa-lib'
  'dbus'
  'fontconfig'
  'freetype2'
  'glibc>=2.39'
  'gtk3'
  'libayatana-appindicator'
  'libgcc'
  'libglvnd'
  'libpipewire'
  'libpulse'
  'libstdc++'
  'libxcb'
  'openssl'
  'systemd'
  'webkit2gtk-4.1'
  'xdotool'
)
optdepends=(
  'ffmpeg: video and live stream media layers'
  'i2c-tools: SMBus/I2C RGB memory module support'
  'zenity: progress window during the first start'
)
provides=('hypercolor')
conflicts=('hypercolor')
options=('!strip' '!debug' '!purge' '!zipman')
install=hypercolor-official.install
_base="https://updates.hypercolor.lighting/releases/${pkgver}"
source_x86_64=("${_base}/hypercolor_${pkgver}_amd64.deb")
source_aarch64=("${_base}/hypercolor_${pkgver}_arm64.deb")
noextract=("hypercolor_${pkgver}_amd64.deb" "hypercolor_${pkgver}_arm64.deb")
sha256sums_x86_64=('68746e581c785e7cfbaffb4d5f7b862b5409f8be4bfa2c1876cf1058c293c81f')
sha256sums_aarch64=('88f2fa8c36c7b41c85de6413596cc7bb29d2b08e970ab341b6f59bb8c61e4a5f')

package() {
  local deb="hypercolor_${pkgver}_amd64.deb"
  [[ "${CARCH}" == aarch64 ]] && deb="hypercolor_${pkgver}_arm64.deb"
  bsdtar -xOf "${srcdir}/${deb}" data.tar.xz | bsdtar -xpf - -C "${pkgdir}" --no-same-owner
  install -d "${pkgdir}/usr/share/licenses"
  mv "${pkgdir}/usr/share/doc/hypercolor" "${pkgdir}/usr/share/licenses/${pkgname}"
  rmdir --ignore-fail-on-non-empty "${pkgdir}/usr/share/doc"
}

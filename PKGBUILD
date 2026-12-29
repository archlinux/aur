# Maintainer: robertfoster
pkgname=onair-bin
_pkgname="${pkgname%-bin}"
pkgver=5.8 # renovate: datasource=github-releases depName=adswill/OnAir
pkgrel=1
pkgdesc="SDR receiver for digital TV (DVB-T/T2, DVB-S/S2, ATSC), DAB+, FM, DRM, ADS-B, GNSS and DMR"
arch=('x86_64' 'aarch64')
url="https://github.com/adswill/OnAir"
license=('GPL-3.0-only' 'BSL-1.0')
depends=('dbus' 'glfw' 'glibc' 'hackrf' 'hicolor-icon-theme' 'libgcc'
  'libstdc++' 'libusb' 'openssl' 'zlib')
makedepends=('cmake')
optdepends=('zenity: file dialogs'
  'soapyrtlsdr: RTL-SDR support through SoapySDR'
  'soapyairspy: Airspy support through SoapySDR')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!debug' '!strip')
# OnAir is linked against the SoapySDR 0.8 ABI; 0.9 reorders Device's vtable,
# so a private 0.8.1 copy is shipped next to the other bundled libraries
_soapyver=0.8.1
source=("https://github.com/pothosware/SoapySDR/archive/refs/tags/soapy-sdr-${_soapyver}.tar.gz")
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_amd64.deb")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}_${pkgver}_arm64.deb")
noextract=("${_pkgname}_${pkgver}_amd64.deb" "${_pkgname}_${pkgver}_arm64.deb")

prepare() {
  mkdir -p "${srcdir}/deb"
  bsdtar -xOf "${srcdir}/${_pkgname}_${pkgver}"_*.deb 'data.tar.*' |
    bsdtar -xf - -C "${srcdir}/deb"
}

build() {
  cmake -B soapy -S "SoapySDR-soapy-sdr-${_soapyver}" \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
    -DENABLE_APPS=OFF -DENABLE_DOCS=OFF -DENABLE_TESTS=OFF \
    -DENABLE_PYTHON=OFF -DENABLE_PYTHON3=OFF
  cmake --build soapy
}

package() {
  cp -a "${srcdir}/deb/usr" "${pkgdir}/"

  # the binaries hardcode RUNPATH and a lookup path to the Debian multiarch
  # directory holding the bundled SDR driver libraries, so keep it as shipped
  rm -r "${pkgdir}/usr/share/doc"
  install -Dm644 "${srcdir}/deb/usr/share/doc/OnAir/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  local _libdir="${pkgdir}/usr/lib/${CARCH}-linux-gnu/onair"
  cp -a soapy/lib/libSoapySDR.so.0.8* "${_libdir}/"
  install -Dm644 "SoapySDR-soapy-sdr-${_soapyver}/LICENSE_1_0.txt" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.SoapySDR"

  find "${pkgdir}" -type d -exec chmod 755 {} +
}

sha256sums=('a508083875ed75d1090c24f88abef9895ad65f0f1b54e96d74094478f0c400e6')
sha256sums_x86_64=('08a434c3f39ecc18c90e350f534708777ea6e04946905635b43800229fbab997')
sha256sums_aarch64=('e623d8263b675b9e15c57a8ea10005e3ac3859b3d96381d4b428fe1f0a8acc04')

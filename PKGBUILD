# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Antivirus for Linux desktop powered by ClamAV (prebuilt binary package)"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/rustyclam"
license=('GPL-2.0-only' 'Apache-2.0' 'MIT' 'OFL-1.1')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'wayland' 'fontconfig' 'vulkan-icd-loader' 'libmspack')
makedepends=('curl' 'libarchive')
provides=('rustyclam')
conflicts=('rustyclam')
options=('!strip' '!debug')
source=()
sha256sums=()
backup=('etc/rustyclam/helper.json')
install=rustyclam.install

_detect_variant() {
  if [ "${CARCH:-$(uname -m)}" = "aarch64" ]; then
    echo "arm64"
    return
  fi
  local flags
  flags=" $(grep -m1 '^flags' /proc/cpuinfo | cut -d: -f2) "
  if [[ "$flags" != *" sse4_2 "* ]] || [[ "$flags" != *" popcnt "* ]]; then
    echo "v1"
    return
  fi
  if [[ "$flags" != *" avx "* ]] || [[ "$flags" != *" avx2 "* ]] || [[ "$flags" != *" bmi1 "* ]] || [[ "$flags" != *" bmi2 "* ]] || [[ "$flags" != *" fma "* ]] || [[ "$flags" != *" movbe "* ]]; then
    echo "v2"
    return
  fi
  if [[ "$flags" != *" avx512f "* ]] || [[ "$flags" != *" avx512cd "* ]] || [[ "$flags" != *" avx512bw "* ]] || [[ "$flags" != *" avx512dq "* ]] || [[ "$flags" != *" avx512vl "* ]]; then
    echo "v3"
    return
  fi
  echo "v4"
}

_variant="$(_detect_variant)"
if [ "${CARCH:-$(uname -m)}" = "aarch64" ]; then
  _asset="rustyclam-${pkgver}-aarch64_arm64.pkg.tar.zst"
  _sha256="7c9295a57cf4506e9cbdc5e87c5d5186770b8b6f6458067385854aabdedd2ad2"
else
  _asset="rustyclam-${pkgver}-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="ca12354bd6c6b706e828971499c57f491064393c4d1e0f9d7dc3432d3e77e518" ;;
    v2) _sha256="671f2376ec19ac3d872b586a92d156693bcc886dfb952d3e76d1327076b653e7" ;;
    v3) _sha256="d750d23bf2168ec0956fc273d5b0654b92fb5b161fbaf85226a060b08808733d" ;;
    v4) _sha256="d6daf839786184e1919ef06a8aeb504a0bc88bb1030e47fc07370d6273743485" ;;
  esac
fi

prepare() {
  local url="https://github.com/ivlev-dev/rustyclam/releases/download/v${pkgver}/${_asset}"
  curl -L --fail --retry 3 --retry-delay 2 -o "${srcdir}/${_asset}" "${url}"
  echo "${_sha256}  ${srcdir}/${_asset}" | sha256sum -c -
}

package() {
  mkdir -p "${pkgdir}"
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" \
    --exclude '.PKGINFO' --exclude '.BUILDINFO' --exclude '.MTREE' --exclude '.INSTALL'
  chmod 0600 "${pkgdir}/etc/rustyclam/helper.json"
  chmod 0755 "${pkgdir}/var/lib/rustyclam" "${pkgdir}/var/lib/rustyclam/reports"
  chmod 0700 "${pkgdir}/var/lib/rustyclam/quarantine"
}

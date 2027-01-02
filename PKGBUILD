# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam-bin
pkgver=0.1.2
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
  _sha256="5b9f8be9920483638d274d22fdf3e74e3c5c3050a151cdf2be60d897d87ddee8"
else
  _asset="rustyclam-${pkgver}-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="4e1967f42e219aac726ddd0b665431d96b566bbb57a88c778ee093f5c69638c3" ;;
    v2) _sha256="d73c8ad8fbc732534bc8407b0fb2b4969e8d7b80ef876cdf213b575eb6fd2758" ;;
    v3) _sha256="86998c034156e931f96e2ac7418c839f172cb6c9f6799568ed31cf8caa9f562d" ;;
    v4) _sha256="38ed91adecb19671d51440f13cdc9586baab225536ab489bf5d4996190abdf65" ;;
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

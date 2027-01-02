# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam-bin
pkgver=0.1.4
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
  _sha256="944b9be6e1dd737ac573fcd05d2d5f12a87b7ac7aa4c883cc47a6d4ac00a3b32"
else
  _asset="rustyclam-${pkgver}-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="95b3be4b66f2124452eca4a30c5ab0e965d61de3f86bcfd90f32e34f48d33ebc" ;;
    v2) _sha256="f1353e00eb3adff1a089de337cc5082cd8aedc759a9623f50ed8ad34ee0c857b" ;;
    v3) _sha256="4dd9e5da3c3c41d5e367f3cfbb66814794830d352d87995d08dfec4dde7b01d6" ;;
    v4) _sha256="487d10a069871ae7d64ed665b4754cb362c3894165d789d5bc9cf03df9c5272f" ;;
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

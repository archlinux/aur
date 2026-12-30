# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Antivirus for Linux desktop powered by ClamAV (prebuilt binary package)"
arch=('x86_64' 'aarch64')
url="https://github.com/ivlev-dev/rustyclam"
license=('GPL-2.0-only' 'Apache-2.0' 'MIT' 'OFL-1.1')
depends=('glibc' 'gcc-libs' 'libxkbcommon' 'wayland' 'fontconfig' 'vulkan-icd-loader')
provides=('rustyclam')
conflicts=('rustyclam')
options=('!strip' '!debug')
source=()
sha256sums=()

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
  _asset="rustyclam-${pkgver}-1-aarch64_arm64.pkg.tar.zst"
  _sha256="a396401ccb864c6dc2f5e47b8c3501446194bbb95f225f392f0ec8ac3f4ff9fc"
else
  _asset="rustyclam-${pkgver}-1-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="20323c480b033a7b374ff9e2024c8a25f8a6901c142f46dc3977a7aa644d36f7" ;;
    v2) _sha256="c128edac30516bc9781cec96292c570cd50f97f2de2c79e4daa6e13350b2a4f9" ;;
    v3) _sha256="f08bb9dc9201a769e632dc0afa53e45fac8658f9fbfd5790b8b4e864ff92f9d0" ;;
    v4) _sha256="723ddc4b707ab8ad32688b7aacec80cea63b6add712b7ada43e168b7c2a420e2" ;;
  esac
fi

prepare() {
  local url="https://github.com/ivlev-dev/rustyclam/releases/download/v${pkgver}/${_asset}"
  curl -L --fail --retry 3 --retry-delay 2 -o "${srcdir}/${_asset}" "${url}"
  echo "${_sha256}  ${srcdir}/${_asset}" | sha256sum -c -
}

package() {
  bsdtar -xf "${srcdir}/${_asset}" -C "${pkgdir}" \
    --exclude '.PKGINFO' --exclude '.BUILDINFO' --exclude '.MTREE'
}

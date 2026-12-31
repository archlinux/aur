# Maintainer: ivlev.dev <ai@itegroup.ru>

pkgname=rustyclam-bin
pkgver=0.1.1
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
  _asset="rustyclam-${pkgver}-aarch64_arm64.pkg.tar.zst"
  _sha256="81a712d4ef3ebd1cd83146ab915a82ed5121be55125df43c9e647b5ffde337d5"
else
  _asset="rustyclam-${pkgver}-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="30f89959efbf84bb21bb1fbe403406b9188584e6c3b75b6ec7073a598522c1b6" ;;
    v2) _sha256="a271cbde463d68c525fc97e45d782c518fcc2e99ac06cd573261b5f8a0f49530" ;;
    v3) _sha256="d2699a159a4eae143884ec643ae570d38dd3866a67e68ec1c470f2863f41811c" ;;
    v4) _sha256="ff7ae9f8cd89d7e7e30d2ea8e83d7221ceddf97eda58ede6252240382707f11e" ;;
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

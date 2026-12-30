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
  _asset="rustyclam-${pkgver}-aarch64_arm64.pkg.tar.zst"
  _sha256="03818943426f16b9e289fd04fb4937d8fae94dd1320498668c706c6601151d70"
else
  _asset="rustyclam-${pkgver}-x86_64_${_variant}.pkg.tar.zst"
  case "$_variant" in
    v1) _sha256="fc29eccdbb1e1d2580ea6ff1967521e75f284b81427327196ae5dcde58dc8093" ;;
    v2) _sha256="544cb3cd37a7aea589f8ffe16408dd1156343c5ebd92164a90f88cd02379e996" ;;
    v3) _sha256="fe4e6d4f9c583ea66fa17bdc74705b480e1a6a00725d354b80c26d7d60fef6ae" ;;
    v4) _sha256="2a7979715ab5ecfdaf61ffe7876ab714468a1ac3bb365bc53d7fb1db41f91b41" ;;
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

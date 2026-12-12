# Maintainer: stef204 < base64 -d c3RlZjIwNEB5YW5kZXguY29tCg== >

_pkgname=nyxt
pkgname="${_pkgname}-cef"
pkgver=5.2.0
pkgrel=1
pkgdesc="The hacker's web browser, built on Common Lisp and CEF (default renderer)"
arch=('x86_64')
url="https://nyxt-browser.com"
license=('BSD-3-Clause')

# Disable automatic stripping globally to protect the Lisp heap.
# We manually strip the CEF shared libraries at the end of package().
options=('!strip')

install=nyxt.install

depends=(
  'sbcl' 'curl' 'openssl' 'sqlite' 'libfixposix'
  'gtk3' 'nss' 'glib2' 'alsa-lib' 'libxcomposite' 'libxdamage'
  'libxrandr' 'libxtst' 'libxkbcommon' 'libghostty-vt'
)

makedepends=(
  'cmake' 'make' 'git' 'ocicl'
)

optdepends=(
  'webkit2gtk: To compile and run Nyxt with the WebKitGTK renderer instead of CEF'
)

conflicts=("${_pkgname}" "${_pkgname}-git")
provides=("${_pkgname}")

# Locales to include. Only English (US) by default, saving ~130MB.
# CEF's gendered variants (e.g. en-US_FEMININE.pak) are caught by the wildcard.
_locales=('en-US')

_cef_ver="150.0.22+gc1a097e+chromium-150.0.7871.256"
_cef_url="https://github.com/atlas-engineer/cef/releases/download/150.0.22%2Bgc1a097e%2Bchromium-150.0.7871.256/cef_binary_${_cef_ver}_linux64_minimal.tar.bz2"

source=(
  "${_pkgname}-${pkgver}.tar.gz::https://github.com/atlas-engineer/${_pkgname}/archive/refs/tags/${pkgver}.tar.gz"
  "cef_binary.tar.bz2::${_cef_url}"
  "nyxt.sh"
  "nyxt.install"
  "nyxt-cef-flags.lisp"
)

sha256sums=('00b774e48677bedce6862e8f2305f6d5683498b699ab5411862d57d6aa76c509'
            'd63964452b43b1272c6a3a2884e1b6626894662b8a10dab76304bd9fe6d1dea8'
            '88d936258531f216c762b6d4a2e86d6d0fd3e5d396940395e03e4685c9e60b59'
            '7ee2be1965fe1652fe6c317c27d731a4d79056623b43ae56a5bf554e4d80972a'
            '4a9da922783f366c488f7f1f3d92fa5d02b68f45e253e1b96bfdd4c2b3971866')

prepare() {
  cd "${_pkgname}-${pkgver}"

  ocicl -c never install

  local _core
  _core=$(ls ocicl/cl-cef-*/source/lisp/core.lisp)
  local _lib
  _lib=$(ls ocicl/cl-cef-*/source/lisp/library.lisp)

  # ------------------------------------------------------------------
  # PATCH 1: bake the build-time CEF switches into command-line-argv.
  # Appended AFTER `extra` (Nyxt's launch-options) so they take precedence.
  # Multiple --disable-features / --enable-features are merged into a single
  # switch because Chromium keeps only the last duplicate switch.
  # ------------------------------------------------------------------
  local -a _disable=() _enable=() _other=()
  local _line
  while IFS= read -r _line || [ -n "$_line" ]; do
    _line="${_line%%#*}"
    _line="${_line//[[:space:]]/}"
    [ -z "$_line" ] && continue
    case "$_line" in
      --disable-features=*) _disable+=("${_line#--disable-features=}") ;;
      --enable-features=*)  _enable+=("${_line#--enable-features=}") ;;
      *)                    _other+=("$_line") ;;
    esac
  done < "${srcdir}/nyxt-cef-flags.lisp"

  local _lisp="(list" _joined _s
  if [ "${#_disable[@]}" -gt 0 ]; then
    _joined=$(IFS=,; printf '%s' "${_disable[*]}")
    _lisp+=" \"--disable-features=${_joined}\""
  fi
  if [ "${#_enable[@]}" -gt 0 ]; then
    _joined=$(IFS=,; printf '%s' "${_enable[*]}")
    _lisp+=" \"--enable-features=${_joined}\""
  fi
  for _s in "${_other[@]}"; do
    _lisp+=" \"${_s}\""
  done
  _lisp+=")"

  sed -i "s|extra))|extra ${_lisp}))|" "$_core"

  # ------------------------------------------------------------------
  # PATCH 2: use installed system paths instead of the build directory,
  # so the dumped core does not bake in the temporary build path.
  # ------------------------------------------------------------------
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/")|#P"/usr/lib/nyxt/"|g' "$_core"
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/cl-cef-helper")|#P"/usr/lib/nyxt/cl-cef-helper"|g' "$_core"
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/libcl-cef.so")|#P"/usr/lib/nyxt/libcl-cef.so"|g' "$_lib"

  # ------------------------------------------------------------------
  # PATCH 3: internal page geometry + app-shell horizontal boundary.
  # 1. 100vh -> 100%: kills the vertical scrollbar feedback loop.
  # 2. html overflow-x hidden: clips the two measured horizontal
  #    overflows (ul.list -17px pull = 7px; document 12px safe-area
  #    shift) at the viewport edge. Internal pages are app shells;
  #    they never scroll horizontally by design.
  # ------------------------------------------------------------------
  sed -i 's/:min-height "100vh"/:min-height "100%"/g' source/help.lisp
  sed -i 's/`(body/`(html :overflow-x "hidden") `(body/' source/help.lisp

 # Extract CEF into the source tree so CMake can find it
  tar -xjf "${srcdir}/cef_binary.tar.bz2"

  # CEF hardcodes -Werror and -D_FORTIFY_SOURCE=2; Arch injects =3.
  # Strip both across the whole tree to avoid the GCC redefinition error.
  find . -type f \( -name 'CMakeLists.txt' -o -name '*.cmake' \) \
    -exec sed -i -e 's/-Werror//g' -e 's/-D_FORTIFY_SOURCE=[0-9]//g' {} +
}

build() {
  cd "${_pkgname}-${pkgver}"

  export CFLAGS="$CFLAGS -fPIC"
  export CXXFLAGS="$CXXFLAGS -fPIC"

  local _cef_root=$(ls -d cef_binary_*)

  make all \
    CL_SOURCE_REGISTRY="/usr/share/${_pkgname}//" \
    NYXT_RENDERER=cef \
    CEF_ROOT="$PWD/${_cef_root}" \
    PREFIX=/usr
}

package() {
  cd "${_pkgname}-${pkgver}"

  install -d "${pkgdir}/usr/bin"
  install -d "${pkgdir}/usr/lib/${_pkgname}"
  install -d "${pkgdir}/usr/share/applications"
  install -d "${pkgdir}/usr/share/icons/hicolor/256x256/apps"
  install -d "${pkgdir}/usr/share/licenses/${pkgname}"
  install -d "${pkgdir}/usr/share/${_pkgname}"

  install -m 755 nyxt "${pkgdir}/usr/lib/${_pkgname}/nyxt"

  local _cef_build=$(ls -d ocicl/cl-cef-*/build)

  install -m 755 "${_cef_build}/cl-cef-helper" "${pkgdir}/usr/lib/${_pkgname}/"

  find "${_cef_build}" -maxdepth 1 -type f \( -name "*.so" -o -name "*.so.*" \) \
    -exec install -m 755 {} "${pkgdir}/usr/lib/${_pkgname}/" \;
  find "${_cef_build}" -maxdepth 1 -type f \( -name "*.pak" -o -name "*.dat" -o -name "*.bin" -o -name "*.json" \) \
    -exec install -m 644 {} "${pkgdir}/usr/lib/${_pkgname}/" \;

  if [ -d "${_cef_build}/swiftshader" ]; then
    cp -r "${_cef_build}/swiftshader" "${pkgdir}/usr/lib/${_pkgname}/"
  fi

  install -d "${pkgdir}/usr/lib/${_pkgname}/locales"
  for _locale in "${_locales[@]}"; do
    for _file in "${_cef_build}/locales/${_locale}"*; do
      if [ -f "$_file" ]; then
        install -m 644 "$_file" "${pkgdir}/usr/lib/${_pkgname}/locales/"
      fi
    done
  done

  install -m 755 "${srcdir}/nyxt.sh" "${pkgdir}/usr/bin/${_pkgname}"

  if [ -f "assets/${_pkgname}.desktop" ]; then
    install -m 644 "assets/${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${_pkgname}.desktop"
  fi
  if [ -f "assets/icons/${_pkgname}_256x256.png" ]; then
    install -m 644 "assets/icons/${_pkgname}_256x256.png" \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/${_pkgname}.png"
  fi

  cp -r licenses/* "${pkgdir}/usr/share/licenses/${pkgname}/"

  install -m 644 ${_pkgname}.asd "${pkgdir}/usr/share/${_pkgname}/"
  cp -r source libraries "${pkgdir}/usr/share/${_pkgname}/"

  find "${pkgdir}/usr/lib/${_pkgname}" -type f \( -name "*.so" -o -name "*.so.*" \) \
    -exec strip --strip-unneeded {} +
}

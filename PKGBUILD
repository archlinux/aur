# Maintainer: stef204 < base64 -d c3RlZjIwNEB5YW5kZXguY29tCg== >

_pkgname=nyxt
pkgname="${_pkgname}-cef"
pkgver=5.3.3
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
  'cmake' 'make' 'git' 'ocicl' 'patchelf'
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

sha256sums=('4a14216dd0ad5896dd59b62236caf33b8a6e3550935efa314ac9817bb39db518'
            '6b96711a6d36e8a9ed1a30dad5ba3304e690cead87c7b6b52e728a052e5ac122'
            '88d936258531f216c762b6d4a2e86d6d0fd3e5d396940395e03e4685c9e60b59'
            '7ee2be1965fe1652fe6c317c27d731a4d79056623b43ae56a5bf554e4d80972a'
            '4a9da922783f366c488f7f1f3d92fa5d02b68f45e253e1b96bfdd4c2b3971866')

prepare() {
  cd "${_pkgname}-${pkgver}"

  export XDG_CACHE_HOME="${srcdir}/cache"
  export ASDF_OUTPUT_TRANSLATIONS="${srcdir}/asdf-cache:${srcdir}/asdf-cache:"

  ocicl -c never install

  local _core
  _core=$(ls ocicl/cl-cef-*/source/lisp/core.lisp)
  local _lib
  _lib=$(ls ocicl/cl-cef-*/source/lisp/library.lisp)

  # ------------------------------------------------------------------
  # PATCH 0: rewrite absolute ocicl source pathnames to the installed
  # system path, so the dumped core does not bake in the build dir.
  #
  # The cl-clipboard (and any other ocicl) ASDF systems record their
  # source directory as an absolute pathname at load time; that pathname
  # is what the 77 "common-lisp"/ocicl strings in the binary are.
  # Same mechanism as PATCH 2, but for the ocicl dependency tree, which
  # lives outside Nyxt's source/ and is not touched by those seds.
  # ------------------------------------------------------------------
  local _ocicl_dir
  _ocicl_dir=$(ls -d ocicl/cl-clipboard-* 2>/dev/null | head -1)
  sed -i "s|${srcdir}/${_pkgname}-${pkgver}/ocicl/cl-clipboard-[^/]*|/usr/share/${_pkgname}|g" \
    "$_ocicl_dir/cl-clipboard.asd" 2>/dev/null || true

  find ocicl -type f \( -name '*.asd' -o -name '*.lisp' \) \
    -exec sed -i "s|${srcdir}/${_pkgname}-${pkgver}/ocicl|/usr/share/${_pkgname}|g" {} +

  # ------------------------------------------------------------------
  # PATCH 1: bake the build-time CEF switches into command-line-argv.
  # Appended AFTER `extra` (Nyxt's launch-options) so they take precedence.
  # Multiple --disable-features / --enable-features are merged into a single
  # switch because Chromium keeps only the last duplicate switch.
  #
  # Verified against cl-cef commit 4e5ffc6 (the pin in 5.3.3's ocicl.csv):
  # `command-line-argv (extra)` still ends with `... extra))`, so this sed
  # pattern remains valid.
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
  #
  # Verified against cl-cef commit 4e5ffc6: all three pathname forms
  # still exist in core.lisp and library.lisp.
  # ------------------------------------------------------------------
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/")|#P"/usr/lib/nyxt/"|g' "$_core"
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/cl-cef-helper")|#P"/usr/lib/nyxt/cl-cef-helper"|g' "$_core"
  sed -i 's|(asdf:system-relative-pathname :cl-cef "build/libcl-cef.so")|#P"/usr/lib/nyxt/libcl-cef.so"|g' "$_lib"

  # ------------------------------------------------------------------
  # PATCH 3: app-shell layout for internal nyxt:// pages.
  #
  # Internal pages are injected via document.documentElement.innerHTML
  # without a doctype (Quirks Mode). In that mode Chromium uses BODY as
  # the scrolling element and computes a phantom vertical overflow when
  # HTML clips overflow-x, leaving a permanent vertical scrollbar even
  # when all content fits in the viewport.
  #
  # Every internal page gets (style %buffer%) injected into <head> by
  # the internal-page wrapper in renderer-script.lisp. Wrap that call
  # with app-shell CSS: HTML becomes the fixed non-scrolling viewport
  # and BODY becomes the full-height scroll container. This fixes
  # nyxt://new/, bookmark/history/buffer listings, settings, manual,
  # etc. in one place, without affecting status/message/prompt buffers.
  # Guarded so re-running prepare() on an already-patched tree is a no-op.
  # ------------------------------------------------------------------
  if ! grep -q 'html{height:100%;margin:0;overflow:hidden}' source/renderer-script.lisp; then
    sed -i 's|(style %buffer%)|(uiop:strcat "html{height:100%;margin:0;overflow:hidden}body{height:100%;margin:0;box-sizing:border-box;overflow-y:auto;overflow-x:hidden}" (style %buffer%))|' source/renderer-script.lisp
  fi

  # Extract CEF into the source tree so CMake can find it
  tar -xjf "${srcdir}/cef_binary.tar.bz2"

  # CEF hardcodes -Werror and -D_FORTIFY_SOURCE=2; Arch injects =3.
  # Strip both across the whole tree to avoid the GCC redefinition error.
  find . -type f \( -name CMakeLists.txt -o -name '*.cmake' \) \
    -exec sed -i -e 's/-Werror//g' -e 's/-D_FORTIFY_SOURCE=[0-9]//g' {} +
}

build() {
  cd "${_pkgname}-${pkgver}"

  export CFLAGS="$CFLAGS -fPIC -ffile-prefix-map=${srcdir}=."
  export CXXFLAGS="$CXXFLAGS -fPIC -ffile-prefix-map=${srcdir}=."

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

  # Install cl-clipboard's native library from the CEF build dir, not from a
  # find over the whole srcdir (which can pick a copy carrying build-tree paths).
  find "${_cef_build}" -maxdepth 1 -type f -name 'libcl-clipboard.so' \
    -exec install -m 755 {} "${pkgdir}/usr/lib/${_pkgname}/" \;

  # Remove $srcdir RPATH/RUNPATH embedded by CMake in the CEF binaries.
  # The wrapper sets LD_LIBRARY_PATH=/usr/lib/nyxt, so the libraries
  # are still found at runtime without the build-tree path.
  find "${pkgdir}/usr/lib/${_pkgname}" -type f \
    \( -name "*.so" -o -name "*.so.*" -o -name "cl-cef-helper" \) \
    -exec patchelf --remove-rpath {} \;

  find "${pkgdir}/usr/lib/${_pkgname}" -type f \( -name "*.so" -o -name "*.so.*" \) \
    -exec strip --strip-unneeded {} +
}

# Maintainer: Alexandros Theodotou <alex at zrythm dot org>
# Contributor: Milkii Brewster <milkii on Freenode IRC>

_pkgname=zrythm
pkgname=${_pkgname}-debug-git
pkgver=2.0.0.alpha.10.r256.gaaf367471
pkgrel=1
pkgdesc='A highly automated and intuitive digital audio workstation (debug git build)'
arch=('x86_64' 'aarch64')
url='https://www.zrythm.org/'
license=('LicenseRef-ZrythmLicense')
depends=(
  'alsa-lib' 'bash' 'glibc' 'hicolor-icon-theme'
  'libdrm' 'libelf' 'libgcc' 'libglvnd' 'libice' 'libsm' 'libx11' 'libxcb'
  'mesa' 'shared-mime-info' 'systemd-libs' 'wayland'
  'xcb-util-cursor' 'xcb-util-image' 'xcb-util-keysyms'
  'xcb-util-renderutil' 'xcb-util-wm' 'xdg-utils'
)
makedepends=(
  'cmake' 'flex' 'fontconfig' 'freetype2' 'gettext' 'git' 'help2man'
  'itstool' 'jack2' 'ladspa' 'libfontenc' 'libxaw' 'libxcomposite'
  'libxcursor' 'libxdamage' 'libxext' 'libxfixes' 'libxi' 'libxinerama'
  'libxkbfile' 'libxmu' 'libxpm' 'libxrandr' 'libxrender' 'libxres'
  'libxss' 'libxt' 'libxtst' 'libxv' 'libxml2' 'libxxf86vm' 'ninja'
  'pax-utils' 'pkgconf' 'python' 'python-pip' 'sassc' 'xcb-util-errors'
  'xorgproto'
)
optdepends=(
  'jack: JACK audio/MIDI backend'
  'libpulse: PulseAudio backend'
  'realtime-privileges: for real-time scheduling privileges'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}" "${_pkgname}-git")
source=("$_pkgname::git+https://github.com/zrythm/zrythm.git#branch=master")
sha256sums=('SKIP')
options=(debug strip)

pkgver() {
  cd "$srcdir/$_pkgname"
  git describe --long --tags 2>/dev/null | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' ||
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/$_pkgname"

  git submodule update --init --recursive

  python -m venv "$srcdir/venv"
  "$srcdir/venv/bin/python" -m pip install \
    --disable-pip-version-check \
    'conan==2.34.0'

  export CONAN_HOME="$srcdir/conan-home"
  export PATH="$srcdir/venv/bin:$PATH"
  "$srcdir/venv/bin/conan" config install conan
  if ! "$srcdir/venv/bin/conan" remote list | grep -q '^conan-local-index'; then
    "$srcdir/venv/bin/conan" remote add conan-local-index ext/conan-center-index
  fi
  "$srcdir/venv/bin/python" tools/export_conan_recipes.py
}

build() {
  cd "$srcdir/$_pkgname"

  export CONAN_HOME="$srcdir/conan-home"
  export PATH="$srcdir/venv/bin:$PATH"
  export QT_QPA_PLATFORM=offscreen
  local jobs=$(( $(nproc) - 2 ))
  local host_profile=gcc_debug
  local build_profile=gcc_release
  if [[ $CARCH == aarch64 ]]; then
    host_profile=gcc_debug_aarch64
    build_profile=gcc_release_aarch64
  fi

  conan install . \
    -pr:h "$host_profile" \
    -pr:b "$build_profile" \
    --build=missing \
    --lockfile=conan.lock \
    -c:a tools.build:jobs="$jobs"

  cmake --preset default \
    -DCMAKE_INSTALL_PREFIX=/opt/zrythm \
    -DZRYTHM_TESTS=OFF \
    -DZRYTHM_QML_TESTS=OFF \
    -DZRYTHM_E2E_TESTS=OFF \
    -DZRYTHM_BENCHMARKS=OFF \
    -DZRYTHM_STRICT=OFF \
    -DZRYTHM_STRICT_SPHINX_OPTS=OFF \
    -DZRYTHM_VERIFY_INTERFACE_HEADER_SETS=OFF \
    -DZRYTHM_USER_MANUAL=OFF \
    -DZRYTHM_MANPAGE=ON \
    -DZRYTHM_SHELL_COMPLETIONS=ON \
    -DZRYTHM_WITH_JACK=ON \
    -DZRYTHM_WITH_LIBDW=ON

  cmake --build conanbuild/Debug --parallel "$jobs"
}

package() {
  cd "$srcdir/$_pkgname"

  DESTDIR="$pkgdir" cmake --install conanbuild/Debug
  "$pkgdir/opt/zrythm/bin/zrythm" --verify-installation

  install -dm755 "$pkgdir/usr/bin"
  ln -s /opt/zrythm/bin/zrythm "$pkgdir/usr/bin/zrythm"
  ln -s /opt/zrythm/bin/zrythm-headless "$pkgdir/usr/bin/zrythm-headless"

  local f
  for f in "$pkgdir"/opt/zrythm/share/applications/*.desktop; do
    [[ -e "$f" ]] || continue
    install -Dm644 "$f" "$pkgdir/usr/share/applications/${f##*/}"
  done
  for f in "$pkgdir"/opt/zrythm/share/metainfo/*.xml; do
    [[ -e "$f" ]] || continue
    install -Dm644 "$f" "$pkgdir/usr/share/metainfo/${f##*/}"
  done
  for f in "$pkgdir"/opt/zrythm/share/mime/packages/*.xml; do
    [[ -e "$f" ]] || continue
    install -Dm644 "$f" "$pkgdir/usr/share/mime/packages/${f##*/}"
  done

  if [[ -d "$pkgdir/opt/zrythm/share/icons/hicolor" ]]; then
    install -dm755 "$pkgdir/usr/share/icons"
    cp -a "$pkgdir/opt/zrythm/share/icons/hicolor" "$pkgdir/usr/share/icons/"
  fi
  for f in "$pkgdir"/opt/zrythm/share/man/*.1; do
    [[ -e "$f" ]] || continue
    install -Dm644 "$f" "$pkgdir/usr/share/man/man1/${f##*/}"
  done
  if [[ -d "$pkgdir/opt/zrythm/share/bash-completion" ]]; then
    install -dm755 "$pkgdir/usr/share"
    cp -a "$pkgdir/opt/zrythm/share/bash-completion" "$pkgdir/usr/share/"
  fi
  if [[ -d "$pkgdir/opt/zrythm/share/fish/vendor_completions.d" ]]; then
    install -dm755 "$pkgdir/usr/share/fish"
    cp -a "$pkgdir/opt/zrythm/share/fish/vendor_completions.d" "$pkgdir/usr/share/fish/"
  fi

  if [[ -f "$pkgdir/usr/share/fish/vendor_completions.d/zrythm.fish" ]]; then
    sed -i "s|${srcdir}||g" "$pkgdir/usr/share/fish/vendor_completions.d/zrythm.fish"
  fi

  install -Dm644 LICENSES/LicenseRef-ZrythmLicense.txt \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 TRADEMARKS.md \
    "${pkgdir}/usr/share/licenses/${pkgname}/TRADEMARKS.md"
}

# vim:set ts=2 sw=2 et:

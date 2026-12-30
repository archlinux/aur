# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.14
pkgrel=2
pkgdesc="Fast, feature-rich, cross-platform terminal emulator written in V (source build)"
arch=('x86_64' 'aarch64')
url="https://witty-terminal.github.io/"
license=('MIT')
depends=(
  'fontconfig'
  'freetype2'
  'glib2'
  'glibc'
  'harfbuzz'
  'hicolor-icon-theme'
  'libgcc'
  'libglvnd'
  'libpng'
  'libstdc++'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
  'oniguruma'
  'zlib'
)
# Build against unpatched upstream V (vlang is currently in AUR, not Arch [extra]).
makedepends=(
  'clang'
  'gettext'
  'make'
  'ncurses'
  'pkgconf'
  'vlang'
  'wayland'
  'wayland-protocols'
)
optdepends=(
  'bash-completion: Bash completion support'
  'fish: Fish shell integration and completions'
  'nautilus-python: Nautilus file manager extension'
  'wayland: Wayland session support'
  'zsh: Zsh shell integration and completions'
)
conflicts=('witty-bin')
_uicommit=ff934e46656379ee41b37729865597fbbf00c8fe
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('d24e7333aaac1f5fc93b4afb7dc390dd6b71794c35ae4a5d77684dafec1e585c'
            'b75c49f029c270a6d8a5db1c3a8f2c876eeee41220f732d58a44f07f0e94cade')

prepare() {
  local witty_dir="${srcdir}/witty-${pkgver}"

  mkdir -p "${witty_dir}/.witty-build/ui-modules"
  rm -rf "${witty_dir}/.witty-build/ui-modules/ui"
  cp -a "${srcdir}/ui-${_uicommit}" "${witty_dir}/.witty-build/ui-modules/ui"
  printf '%s\n' "${_uicommit}" > "${witty_dir}/.witty-build/ui-modules/ui/.witty-ui"
}

build() {
  local witty_dir="${srcdir}/witty-${pkgver}"

  cd "$witty_dir" || return 1
  export VEXE="$(command -v v)"
  export VFLAGS='-cc clang'
  export WITTY_BACKEND=c
  export WITTY_SHADERS_SOURCE=1
  export WITTY_HARFBUZZ_SOURCE=1

  "${VEXE}" -b c -path "${PWD}|@vlib|@vmodules" run tools/build install \
    --system \
    -Dversion-string="${pkgver}" \
    -Doptimize=ReleaseFast \
    -Dstrip=true \
    -Demit-docs=false \
    --prefix "${srcdir}/stage/usr"
}

package() {
  install -dm755 "${pkgdir}/usr"
  cp -a "${srcdir}/stage/usr/." "${pkgdir}/usr/"

  for doc in LICENSE NOTICE; do
    if [[ -f "${srcdir}/witty-${pkgver}/${doc}" ]]; then
      install -Dm644 "${srcdir}/witty-${pkgver}/${doc}" "${pkgdir}/usr/share/licenses/${pkgname}/${doc}"
    fi
  done

  for desktop in "${pkgdir}"/usr/share/applications/*.desktop; do
    [[ -f "$desktop" ]] || continue
    sed -i "s|${srcdir}/stage||g" "$desktop"
  done

  for pc in "${pkgdir}"/usr/share/pkgconfig/*.pc; do
    [[ -f "$pc" ]] || continue
    sed -i "s|${srcdir}/stage||g" "$pc"
  done
}

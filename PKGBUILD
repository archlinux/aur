# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.15
pkgrel=1
pkgdesc="Fast, native terminal built for humans and AI agents, written in V (source build)"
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
  'wayland'
  'zlib'
)
# Bootstrap the exact V and vc commits recorded in the 0.0.15 release SBOM
# because AUR vlang (0.5.2-1) fails to compile witty 0.0.15.
makedepends=(
  'clang'
  'gettext'
  'make'
  'ncurses'
  'pkgconf'
  'wayland-protocols'
)
optdepends=(
  'bash-completion: Bash completion support'
  'fish: Fish shell integration and completions'
  'nautilus-python: Nautilus file manager extension'
  'zsh: Zsh shell integration and completions'
)
conflicts=('witty-bin')
_vcommit=afb71cba36032c14a5aaa2193d12c7b1b9099a35
_vccommit=2fe3b09a2b0a06426771be95423ad4223d20f01b
_uicommit=ff934e46656379ee41b37729865597fbbf00c8fe
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "v-${_vcommit}.tar.gz::https://github.com/vlang/v/archive/${_vcommit}.tar.gz"
        "vc-${_vccommit}.tar.gz::https://github.com/vlang/vc/archive/${_vccommit}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('8359328eb6e0ebf4a1c8f7ef40654afda3146135c988f7841fcb415420a32382'
            '2f660866ff4bb6b70b205da5607319657cc2455272b2b10c58fddb0dbecf2a8b'
            'd95ebe675ae717b51452188f34ce968281402ef639ad869377a91f207e83d893'
            'b75c49f029c270a6d8a5db1c3a8f2c876eeee41220f732d58a44f07f0e94cade')

prepare() {
  local v_dir="${srcdir}/v-${_vcommit}"
  local witty_dir="${srcdir}/witty-${pkgver}"

  rm -rf "${v_dir}/vc"
  mv "${srcdir}/vc-${_vccommit}" "${v_dir}/vc"

  mkdir -p "${witty_dir}/.witty-build/ui-modules"
  rm -rf "${witty_dir}/.witty-build/ui-modules/ui"
  cp -a "${srcdir}/ui-${_uicommit}" "${witty_dir}/.witty-build/ui-modules/ui"
  printf '%s\n' "${_uicommit}" > "${witty_dir}/.witty-build/ui-modules/ui/.witty-ui"
}

build() {
  local v_dir="${srcdir}/v-${_vcommit}"
  local witty_dir="${srcdir}/witty-${pkgver}"

  make -C "$v_dir" local=1 CC=clang VFLAGS='-cc clang'

  cd "$witty_dir" || return 1
  export PATH="${v_dir}:${PATH}"
  export VEXE="${v_dir}/v"
  export VFLAGS='-cc clang'
  export CC=clang
  export CXX=clang++
  export WITTY_BACKEND=c
  export WITTY_SHADERS_SOURCE=1
  export WITTY_HARFBUZZ_SOURCE=1

  "${VEXE}" -b c -path "${PWD}|${v_dir}/vlib|@vmodules" run tools/build install \
    --system \
    -Dcc=clang \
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

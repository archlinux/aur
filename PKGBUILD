# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.17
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
# Bootstrap the exact V and vc commits recorded in the 0.0.17 release SBOM
# because AUR vlang (0.5.2-1) fails to compile witty 0.0.17.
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
_vcommit=71bc35dde8a83b9a71660d97cbd54e60bdd48958
_vccommit=605d498aa27e5b7c750faf6456063624feb66a72
_uicommit=c7b05b6dc2dea4757959e42176e2e79536e3d31d
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "v-${_vcommit}.tar.gz::https://github.com/vlang/v/archive/${_vcommit}.tar.gz"
        "vc-${_vccommit}.tar.gz::https://github.com/vlang/vc/archive/${_vccommit}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('511ea84c71469b3b0a940985ca897f354472215c7c03d7de3386c6d1ca12b514'
            'b80388514e164766e52e8c11e572747daf52936d726eeaea8420a3eda2ff87d0'
            '4e0aa45a95425559e26d8cc9adae5f8479d45c6e7ea745ff51c3c6acdaebae9a'
            '04605690588835fab1759d57425c620ff9ac65c89e08947359407d3990d46cc0')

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

  "${VEXE}" -b c -path "${PWD}/modules|${v_dir}/vlib|@vmodules" run tools/build install \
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

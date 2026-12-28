# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.10
pkgrel=1
pkgdesc="Fast, feature-rich, cross-platform terminal emulator written in V (source build)"
arch=('x86_64' 'aarch64')
url="https://witty-terminal.github.io/"
license=('MIT')
depends=(
  'freetype2'
  'gcc-libs'
  'glib2'
  'glibc'
  'libglvnd'
  'libx11'
  'libxcursor'
  'libxi'
  'libxrandr'
)
# Build against the exact V, vc, and vlang/ui commits pinned by upstream
# witty (.github/scripts/install-v.sh and install_ui.vsh/install-ui.sh),
# applying .github/scripts/patch-v.sh when present (required for 0.0.9;
# retired for upcoming unpatched upstream V releases).
makedepends=(
  'clang'
  'fontconfig'
  'gettext'
  'git'
  'harfbuzz'
  'make'
  'ncurses'
  'oniguruma'
  'pkgconf'
  'wayland'
  'wayland-protocols'
)
optdepends=(
  'bash-completion: Bash completion support'
  'fish: Fish shell integration and completions'
  'wayland: Wayland session support'
  'zsh: Zsh shell integration and completions'
)
provides=('witty')
conflicts=('witty-bin')
_vcommit=abb0ed032a38b4830b3198cd508ef89ce24699bb
_vccommit=188583a143782b69329b3d453217a2b5a05c2668
_uicommit=dcdfbf56aea88fff443897a386297c4567526ffb
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "v-${_vcommit}.tar.gz::https://github.com/vlang/v/archive/${_vcommit}.tar.gz"
        "vc-${_vccommit}.tar.gz::https://github.com/vlang/vc/archive/${_vccommit}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('ffbaea1f442f02cfa392149b0c7a54175992ffa778864f0c535c9247668e1e0a'
            'aa279833c85933722318454a5e6f1d035b07ab2aa16a1105a27e530f726113e2'
            'b942f06b159d5c4cdafa0741a60b4ddc5a61f72f1a7079fbef3deddb665d932d'
            'b0deef7e857d201de65cdffa0b747c6af50e7661f5eb91dfdaacd3dabfab398c')

prepare() {
  local v_dir="${srcdir}/v-${_vcommit}"
  local witty_dir="${srcdir}/witty-${pkgver}"

  if [[ -f "${witty_dir}/.github/scripts/patch-v.sh" ]]; then
    if [[ ! -d "${v_dir}/.git" ]]; then
      git -C "$v_dir" init --quiet
      git -C "$v_dir" config user.name "AUR Builder"
      git -C "$v_dir" config user.email "builder@localhost"
      git -C "$v_dir" add -A
      git -C "$v_dir" commit --quiet -m "base"
    fi

    bash "${witty_dir}/.github/scripts/patch-v.sh" "$v_dir" Linux
  fi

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
  export WITTY_BACKEND=c

  "${VEXE}" -b c -path "${PWD}|@vlib|@vmodules" run tools/build install \
    -Dversion-string="${pkgver}" \
    -Doptimize=ReleaseFast \
    -Dstrip=true \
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

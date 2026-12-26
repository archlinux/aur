# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.9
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
# witty (.github/scripts/install-v.sh and install-ui.sh), patched via
# .github/scripts/patch-v.sh, instead of the rolling distro vlang package.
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
_vcommit=e83d5a08c41121a418b345bf2a88f47d84eef025
_vccommit=dcf7c6cafab57381d087aa7d63de2e22e229cf6f
_uicommit=f4e1cfb82d6f304e5b59592506b6f50d58e0083e
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "v-${_vcommit}.tar.gz::https://github.com/vlang/v/archive/${_vcommit}.tar.gz"
        "vc-${_vccommit}.tar.gz::https://github.com/vlang/vc/archive/${_vccommit}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('f6be669bf86eee069ee5849145d97d12bac432a91e5d772f637bdad48acccf94'
            'fddb54b2a99d161a90e22d531d46fec257a23fdca1baed7657bc82e28053089d'
            '11b6b8cfcc2aeec33a2957eae3209eef0cfd0ade2428cb274bc97da344390dc9'
            '6a45738e1b19438dadb7048fd3507fe8bbb9719f35ed441c53b33a11e1333d6a')

prepare() {
  local v_dir="${srcdir}/v-${_vcommit}"
  local witty_dir="${srcdir}/witty-${pkgver}"

  if [[ ! -d "${v_dir}/.git" ]]; then
    git -C "$v_dir" init --quiet
    git -C "$v_dir" config user.name "AUR Builder"
    git -C "$v_dir" config user.email "builder@localhost"
    git -C "$v_dir" add -A
    git -C "$v_dir" commit --quiet -m "base"
  fi

  bash "${witty_dir}/.github/scripts/patch-v.sh" "$v_dir" Linux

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

  for desktop in "${pkgdir}"/usr/share/applications/*.desktop; do
    [[ -f "$desktop" ]] || continue
    sed -i "s|${srcdir}/stage||g" "$desktop"
  done

  for pc in "${pkgdir}"/usr/share/pkgconfig/*.pc; do
    [[ -f "$pc" ]] || continue
    sed -i "s|${srcdir}/stage||g" "$pc"
  done
}

# Maintainer: Ulises Jeremias <ulisescf.24@gmail.com>
pkgname=witty
pkgver=0.0.11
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
# Build against unpatched upstream V (distro vlang package).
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
  'vlang'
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
_uicommit=888288ffe96f3e042cb3505ca7a9a71ef4c1445b
source=("witty-${pkgver}.tar.gz::https://github.com/witty-terminal/witty/archive/refs/tags/${pkgver}.tar.gz"
        "ui-${_uicommit}.tar.gz::https://github.com/vlang/ui/archive/${_uicommit}.tar.gz")
sha256sums=('192fae843d4b2fd53acfb1bc9868c336a0c7330c1a59d35d91e06328d2e05407'
            'a882e73cb2a8aa1332fb7bd7039ba0942b4b46c9f37ed20bf0c067d6971a3a25')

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

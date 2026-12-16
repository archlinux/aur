# Maintainer: A. Kulkarni <cd+aur [shift-2] terminal.space>

pkgname=multmux-git
_pkgname=multmux
pkgver=1.0.1.r83.g4548946
pkgrel=1
pkgdesc='tmux wrapper providing a main pane of switchable inner sessions plus persistent overflow panes'
arch=('any')
url='https://github.com/DenisDupeyron/multmux'
license=('GPL-3.0-or-later')
depends=(
  'bash>=4.4'
  'coreutils'
  'tmux>=3.5'
)
makedepends=('git')
checkdepends=('bats' 'zsh')
optdepends=(
  'bash-completion: tab completion in bash'
  'wl-clipboard: copy tmux selection to clipboard under Wayland'
  'xclip: copy tmux selection to clipboard under X11'
)
provides=("${_pkgname}=${pkgver%%.r*}")
conflicts=("${_pkgname}")
source=(
  "${pkgname}::git+${url}.git"
  'remove-update-uninstall.patch'
)
sha256sums=('SKIP'
            '14d2eafedebc0835f8c18345bba052f3601f690f572f502bc4aa799ed098550a')

pkgver() {
  cd "${pkgname}"
  local _version
  _version="$(sed -n 's/^VERSION="\([0-9.]*\)"$/\1/p' multmux)"
  printf '%s.r%s.g%s' \
    "${_version:-0}" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "${pkgname}"

  # Removes the update and uninstall commands (they would install a second
  # copy under ~/.local and delete files pacman owns), along with their
  # tests and completions.
  patch -Np1 -i ../remove-update-uninstall.patch
}

check() {
  cd "${pkgname}"
  HOME="${srcdir}/check-home" bats tests/unit
}

package() {
  cd "${pkgname}"

  install -Dm755 multmux "${pkgdir}/usr/bin/multmux"
  install -Dm644 defaults/multmux.conf "${pkgdir}/etc/multmux.conf"
  install -dm755 "${pkgdir}/etc/multmux.conf.d"

  install -Dm644 completions/multmux.bash \
    "${pkgdir}/usr/share/bash-completion/completions/multmux"
  install -Dm644 completions/multmux.zsh \
    "${pkgdir}/usr/share/zsh/site-functions/_multmux"

  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

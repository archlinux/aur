# Maintainer: Agildo Gomes da Silva <agomesdasilva99@gmail.com>
# Repositório: https://github.com/juglesbass/AgildoDockCpp_Wayland — etiqueta v${pkgver}.
# Fluxo rápido:
#   updpkgsums
#   makepkg -fci
#   makepkg --printsrcinfo > .SRCINFO   # obrigatório para o servidor AUR
#   cd .. && aurpublish agildodock        # ou: git clone ssh://aur@aur.archlinux.org/agildodock.git

pkgname=agildodock

# ─── Repositório no GitHub (tarball archive/refs/tags/v${pkgver}.tar.gz) ────
_githubuser=juglesbass
_repo=AgildoDockCpp_Wayland # pasta ao extrair: ${_repo}-${pkgver}

pkgver=2.3.0
pkgrel=1

pkgdesc="Liquid Glass dock and integrated macOS-style top bar for Wayland (KDE Plasma / Hyprland)"
arch=("x86_64")
url="https://github.com/${_githubuser}/${_repo}"
license=("GPL-3.0-or-later")

depends=(
  "gcc-libs"
  "glib2"
  "glibc"
  "kconfig"
  "kglobalaccel"
  "kguiaddons"
  "kirigami"
  "kpipewire"
  "kwindowsystem"
  "layer-shell-qt"
  "libpulse"
  "qt6-base"
  "qt6-declarative"
  "qt6-shadertools"
  "qt6-wayland"
  "wayland"
)
makedepends=(
  "cmake"
  "extra-cmake-modules"
  "ninja"
  "pkgconf"
  "plasma-wayland-protocols"
  "qt6-tools"
)
optdepends=(
  "pipewire-pulse: PipeWire PulseAudio server for native audio controls"
  "networkmanager: native D-Bus Wi-Fi and VPN controls in Control Center"
  "bluez: Bluetooth quick controls in Control Center"
  "power-profiles-daemon: power profile switcher in Control Center"
  "kde-cli-tools: optional fallback for Terminal=true .desktop entries"
  "agildomonitor: quick-launch full system monitor from the top bar hardware popup"
  "agildowin: Hyprland Game Mode, Zen Mode, and unified LIFO minimization sync"
)

install="${pkgname}.install"

validpgpkeys=()

_source_file="${_repo}-${pkgver}.tar.gz"
# ATENÇÃO: não envies SKIP ao servidor AUR com tarball estático — corre «updpkgsums» aqui primeiro.
source=("${_source_file}::https://github.com/${_githubuser}/${_repo}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('234a68797f07adef6f424b3233619f52039d0cc117b582c86d8d89f25f3f30c0')

build() {
  cd "${srcdir}/${_repo}-${pkgver}"

  cmake -S . -B build -G Ninja \
    -DCMAKE_BUILD_TYPE=None \
    -DCMAKE_INSTALL_PREFIX=/usr \
    -Wno-dev

  # Limita o paralelismo pela menor entre -jN (ou nproc) e ~1 job a cada 1,5 GiB de RAM,
  # evitando saturacao de memoria/OOM em sistemas com muitos threads e 8 GB de RAM
  # (inclusive quando /etc/makepkg.conf define MAKEFLAGS="-j$(nproc)" por padrao).
  local _jobs _mem_mb _mem_jobs
  if [[ "${MAKEFLAGS:-}" =~ -j[[:space:]]*([0-9]+) ]]; then
    _jobs="${BASH_REMATCH[1]}"
  else
    _jobs="$(nproc)"
  fi
  _mem_mb="$(awk '/^MemTotal:/ {print int($2/1024)}' /proc/meminfo 2>/dev/null || echo 4096)"
  _mem_jobs="$(( _mem_mb / 1536 ))"
  (( _mem_jobs < 1 )) && _mem_jobs=1
  (( _jobs > _mem_jobs )) && _jobs="${_mem_jobs}"

  cmake --build build --parallel "${_jobs}"
}

check() {
  cd "${srcdir}/${_repo}-${pkgver}"
  QT_QPA_PLATFORM=offscreen LANG=C.UTF-8 ctest --test-dir build --output-on-failure
}

package() {
  cd "${srcdir}/${_repo}-${pkgver}"

  DESTDIR="${pkgdir}" cmake --install build
}

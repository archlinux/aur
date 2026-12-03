# Maintainer: Thiago Lucio <thiago.dev.lucio@gmail.com>

pkgname=jfshell-git
pkgbase=jfshell
_pkgname=jfshell
pkgver=0.9.8.1.r78.gcd18a9c
pkgrel=1
pkgdesc='Modular GTK4/libadwaita status panel and shell for the jff Wayland compositor (git version)'
arch=('any')
url='https://github.com/JFF-WM/jfshell'
license=('AGPL-3.0-or-later')
depends=(
  'python>=3.12'
  'gtk4'
  'libadwaita'
  'gtk4-layer-shell'
  'webkitgtk-6.0'
  'python-gobject'
  'python-cairo'
  'python-aiohttp'
  'python-aiosqlite'
  'python-beautifulsoup4'
  'python-cairosvg'
  'python-cffi'
  'python-colorama'
  'python-dbus-fast'
  'python-dbus-next'
  'python-distro'
  'python-lazy-loader'
  'python-numpy'
  'python-orjson'
  'python-pillow'
  'python-psutil'
  'python-pygments'
  'python-pyudev'
  'python-rapidfuzz'
  'python-requests'
  'python-rich'
  'python-structlog'
  'python-tldextract'
  'python-unidecode'
  'python-validators'
  'python-watchdog'
  # AUR:
  'python-pulsectl'
)
makedepends=('git')
optdepends=(
  'networkmanager: network manager plugin (nmcli)'
  'bluez-utils: bluetooth plugin (bluetoothctl)'
  'power-profiles-daemon: power profile switching (powerprofilesctl)'
  'wl-clipboard: clipboard plugin (wl-copy)'
  'udisks2: removable device handling (udisksctl)'
  'flatpak: Flatpak support in the app launcher'
  'pacman-contrib: update checks (checkupdates)'
  'xdg-utils: opening files and URLs (xdg-open)'
  'kitty: terminal used by some launcher actions'
  'nvidia-utils: NVIDIA GPU stats in the system monitor (nvidia-smi)'
  'amdgpu_top: AMD GPU stats in the system monitor'
  'python-pyamdgpuinfo: AMD GPU stats in the system monitor (AUR)'
)
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  local _ver
  _ver=$(sed -n 's/^version = "\(.*\)"/\1/p' pyproject.toml | head -n1)
  printf '%s.r%s.g%s' "$_ver" \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short HEAD)"
}

package() {
  cd "$_pkgname"

  make DESTDIR="$pkgdir" PREFIX=/usr PYTHON=/usr/bin/python3 install

  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md CONTRIBUTING.md docs/*.md -t "$pkgdir/usr/share/doc/$_pkgname/"
}

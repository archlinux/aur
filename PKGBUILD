# Maintainer: Mark Wagie <mark dot wagie at proton dot me>
# Contributor: Victor Fuentes <hyruleterminatriforce@gmail.com>
# Contributor: Filipe Laíns (FFY00) <lains@archlinux.org>
# Contributor: Michael DeGuzis <mdeguzis@gmail.com>
# Contributor: Frederik “Freso” S. Olesen <freso.dk@gmail.com>
# Contributor: Maxime Gauduin <alucryd@archlinux.org>
pkgname=lutris-git
pkgver=0.5.23.r461.gc4660d7
pkgrel=1
pkgdesc="Open Gaming Platform"
arch=('any')
url="https://lutris.net"
license=('GPL-3.0-only')
depends=(
  '7zip'
  'cabextract'
  'curl'
  'glib2'
  'glib-networking'
  'gtk4'
  'hicolor-icon-theme'
  'libnotify'
  'mesa-utils'
  'pciutils'
  'psmisc'
  'python-cairo'
  'python-certifi'
  'python-dbus'
  'python-distro'
  'python-gobject'
  'python-lxml'
  'python-moddb'
  'python-pillow'
  'python-requests'
  'python-setproctitle'
  'python-urllib3'
  'python-yaml'
  'unzip'
  'webkitgtk-6.0'
  'xdg-desktop-portal-impl'
  'xdg-utils'
  'xorg-xrandr'
)
makedepends=(
  'git'
  'meson'
)
checkdepends=(
  'appstream-glib'
  'desktop-file-utils'
  # 'innoextract'
  # 'pciutils'
  # 'python-nose2'
  # 'procps-ng'
  # 'vulkan-tools'
  # 'xorg-server-xvfb'
)
optdepends=(
  'fluidsynth: For games that have MIDI music'
  'gamemode: Allows games to request a temporary set of optimisations'
  'gamescope: Draw the game window isolated from your desktop'
  'gvfs: GVFS backend'
  'innoextract: Extract Inno Setup installers'
  'lib32-gamemode: Allows games to request a temporary set of optimisations (32-bit)'
  'lib32-glibc: for 32bit games support'
  'lib32-gnutls: Required to login to some game platforms (e.g. Ubisoft Connect, EA Origin and GOG)'
  "lib32-mangohud: Display the games' FPS + other information (32-bit)"
  'lib32-mesa-libgl: OpenGL support (32-bit)'
  'lib32-vkd3d: DirectX 12 support (32-bit)'
  'lib32-vulkan-icd-loader: Vulkan support (32-bit)'
  "mangohud: Display the games' FPS + other information"
  'python-cryptography: For reading the Ubisoft Connect game cache'
  'python-evdev: Controller detection'
  'python-pefile: Extract icons from Windows executables'
  'python-pypresence: Discord Rich Presence integration'
  'umu-launcher: For running games through Proton'
  'vkd3d: DirectX 12 support'
  'vulkan-icd-loader: Vulkan support'
  'vulkan-tools: Vulkan support'
  'wine: Easiest way to get all the libraries missing from the Lutris runtime'
  'winetricks: Use system winetricks'
)
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=('git+https://github.com/lutris/lutris.git')
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  arch-meson "${pkgname%-git}" build
  meson compile -C build
}

check() {
  meson test -C build --no-rebuild --print-errorlogs

  # Nose tests require network access, Lutris runtimes & touch files in user diretory
  # cd "${pkgname%-git}"
  # export HOME="$srcdir/${pkgname%-git}/test-env/home"
  # export LIBGL_ALWAYS_SOFTWARE=1
  # python -m venv --clear --without-pip --system-site-packages test-env
  # dbus-run-session xvfb-run test-env/bin/python -I -m nose2 --exclude-ci
}

package() {
  meson install -C build --no-rebuild --destdir "$pkgdir"
}

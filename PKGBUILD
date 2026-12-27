# Maintainer: justinthegeek <gronholz at gmail dot com>
# Contributor: nosduco <nosduco at gmail dot com>

pkgname=streamcontroller-git
_pkgname=streamcontroller
_reponame=StreamController
_appid=com.core447.StreamController
pkgver=1.5.0beta16.r3.g0f43996
pkgrel=1
pkgdesc="An elegant Linux app for the Elgato Stream Deck with support for plugins"
arch=('x86_64' 'aarch64')
url="https://github.com/StreamController/StreamController"
license=('GPL-3.0-or-later')
depends=(
  'dbus'
  'git' # the plugin store clones with it
  'gobject-introspection-runtime'
  'gtk4'
  'hicolor-icon-theme'
  'hidapi'
  'libadwaita'
  'libportal'
  'libportal-gtk4'
  'libpulse'
  'pango'
  'python'
  'python-async-lru'
  'python-cairo'
  'python-cairosvg'
  'python-dasbus'
  'python-dbus'
  'python-evdev'
  'python-fonttools'
  'python-gobject'
  'python-levenshtein'
  'python-loguru'
  'python-matplotlib'
  'python-numpy'
  'python-opencv'
  'python-packaging'
  'python-pillow'
  'python-pip' # installs plugin requirements
  'python-psutil'
  'python-pyclip'
  'python-pyudev'
  'python-pyusb'
  'python-requests'
  'python-rpyc'
  'python-serpent'
  'python-setproctitle'
  'python-typing_extensions'
  'xdg-desktop-portal'
  # Only imported by store plugins, which share the app's environment. Without
  # them the app silently skips the plugin, so they are not optdepends.
  'python-dateutil'
  'python-pytz'
  'python-six'
  'python-websocket-client'
)
makedepends=(
  'cython'
  'git'
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
optdepends=(
  'kdotool: automatic page switching on KDE Plasma'
  'speedtest-cli: Speedtest plugin'
  'xorg-xprop: automatic page switching on X11'
)
provides=("$_pkgname")
conflicts=("$_pkgname")

# Python modules that are not in the official repositories. They go into a
# private environment. Keep the versions in step with upstream's requirements.txt.
_pypi=https://files.pythonhosted.org/packages
source=(
  "git+$url.git"
  "$_pypi/3a/cd/2b9b5b0ecc9a646e33ba6bfcd53af055c3ee04955b539d0ab9c41202b0bc/indexed_bzip2-1.7.0.tar.gz"
  "70-streamcontroller.rules"
)
_wheels=(
  "$_pypi/43/ff/74f23998ad2f93b945c0309f825be92e04e0348e062026998b5eefef4c33/fuzzywuzzy-0.18.0-py2.py3-none-any.whl"
  "$_pypi/76/21/f18688d5ac6af444d2075b969c518916d11d41bb7bfd679e5f0f9450f100/libpulse-0.7-py3-none-any.whl"
  "$_pypi/62/a9/5b119f86dd1a053c55da7d0355fca2ad215bae6f7f4777d46b307a8cc3e9/pulsectl-24.12.0-py2.py3-none-any.whl"
  "$_pypi/24/62/878386c290088c6f614bf50e59c362e23c8aaa86de9a1d74d4ee67108736/pyro5-5.17-py3-none-any.whl"
  "$_pypi/ee/6b/6a07f16a75e2ec74384771a3be49fd7056c09b5136a065860b32a36366aa/python_wayland_extra-0.7.0-py3-none-any.whl"
  "$_pypi/ec/43/82583712f1dd438e9476ab0ea2de50767bc156a035487f48fd7c1af9d50a/streamcontroller_plugin_tools-2.0.2-py3-none-any.whl"
  "$_pypi/86/d7/c38c77c62885a0b6581b3bfb04ab6cd5563192220c40d53502252391fa13/streamcontroller_streamdeck-0.2.1-py3-none-any.whl"
  "$_pypi/a4/0f/b29fa81cf7a44be5b41671424c805fa93f35072191499625552e894d16bf/usb_monitor-1.23-py3-none-any.whl"
)
source+=("${_wheels[@]}")
noextract=("${_wheels[@]##*/}")
sha256sums=(
  'SKIP'
  '3fcdf8edf5d846c17d7200c024d447581a0723b55746d6fdcc610856ac33d42b'
  '9ae30d3363964287887a4036f7ffd967a0738be546a3d6cd3d09910e63e4c979'
  '928244b28db720d1e0ee7587acf660ea49d7e4c632569cad4f1cd7e68a5f0993'
  '63881802afdd0566832ea4c037d39f2e2b832bbe64392f0ec3b3763c126251b7'
  '13a60be940594f03ead3245b3dfe3aff4a3f9a792af347674bde5e716d4f76d2'
  '0e08866d46fe4e315fd1a6403c66e354a6bc75c5cc3d19cd3495bb292ece4eaa'
  'e0ef708b7dc30ea6db72aa82b215a4de5329188ec3d7840a342537b06f289fa2'
  '89172670080401eb2a651aade84a865987b2221776ef4a9408b0447717f960d2'
  '2ccd24c854c941e9ece9732a3f842211b5e150548e13d320480ff3e39bf7e950'
  '4753747dedf862bcdbd3c339c59a0d7ea9e133091e38bc3f8f3133dc217776bd'
)

pkgver() {
  cd "$_reponame"
  # 1.5.0-beta.16-3-g0f43996 -> 1.5.0beta16.r3.g0f43996
  git describe --long --tags --abbrev=7 |
    sed -E 's/^v//; s/-([0-9]+)-(g[0-9a-f]+)$/.r\1.\2/; s/-(alpha|beta|rc)\.?/\1/'
}

prepare() {
  cd "$_reponame"
  # Upstream's entry has no trailing newline, so add one before appending.
  sed -e 's|^Exec=.*|Exec=streamcontroller|' \
      -e '/^Path=/d' \
      -e 's|^Categories=Utility$|Categories=Utility;|' \
      flatpak/launch.desktop > "$srcdir/$_appid.desktop"
  printf '\nStartupWMClass=%s\n' "$_appid" >> "$srcdir/$_appid.desktop"
}

build() {
  cd indexed_bzip2-1.7.0
  # It pins old Cython and setuptools releases, but builds with current ones.
  python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
  local lib="/usr/lib/$_pkgname" whl site
  local pyver=$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')
  local pyfull=$(python -c 'import platform; print(platform.python_version())')

  # Private environment on top of the system packages
  install -d "$pkgdir$lib/venv/bin"
  ln -s /usr/bin/python3 "$pkgdir$lib/venv/bin/python"
  ln -s python "$pkgdir$lib/venv/bin/python3"
  printf '%s\n' 'home = /usr/bin' 'include-system-site-packages = true' \
    "version = $pyfull" > "$pkgdir$lib/venv/pyvenv.cfg"

  site="$lib/venv/lib/python$pyver/site-packages"
  rm -rf "$srcdir/wheels"
  for whl in "${noextract[@]}" indexed_bzip2-1.7.0/dist/*.whl; do
    python -m installer --destdir="$srcdir/wheels" --prefix=/usr "$srcdir/$whl"
  done
  install -d "$pkgdir$site"
  cp -r "$srcdir/wheels/usr/lib/python$pyver/site-packages"/. "$pkgdir$site/"

  # Application
  cd "$_reponame"
  cp -r --no-preserve=ownership -t "$pkgdir$lib" \
    Assets GtkHelper locales src autostart.py globals.py main.py permissons.py style.css VERSION
  install -Dm644 -t "$pkgdir$lib/flatpak" flatpak/autostart{,-native}.desktop
  python -m compileall -q -s "$pkgdir" "$pkgdir$lib"/{src,GtkHelper,locales,*.py}

  install -Dm755 /dev/stdin "$pkgdir/usr/bin/$_pkgname" <<EOF
#!/bin/sh
# Some assets are loaded relative to the working directory
cd $lib || exit 1
exec $lib/venv/bin/python main.py "\$@"
EOF

  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" "$srcdir/70-streamcontroller.rules"
  install -Dm644 -t "$pkgdir/usr/share/applications" "$srcdir/$_appid.desktop"
  install -Dm644 -t "$pkgdir/usr/share/metainfo" "flatpak/$_appid.metainfo.xml"
  install -Dm644 flatpak/icon_256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_appid.png"
}

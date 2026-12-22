# Maintainer: Petar Margetic (Mel34)
_pkgname=rediwm
pkgname=rediwm-git
pkgver=0.4.2.r0.54cf71ef
pkgrel=1
pkgdesc='Independent Wayland desktop environment written in Zig'
arch=('x86_64')
url='https://github.com/oxydizer/rediwm'
license=('MIT' 'Apache-2.0')
depends=(
  'wlroots0.20'
  'vulkan-icd-loader'
  'wayland'
  'xkeyboard-config'
  'libxcb'
  'pixman'
  'freetype2'
  'harfbuzz'
  'fontconfig'
  'librsvg'
  'gdk-pixbuf2'
  'libinput'
  'libpulse'
  'pipewire'
  'poppler-glib'
  'libarchive'
  'libjpeg-turbo'
  'libpng'
  'libwebp'
  'readline'
  'glib2'
  'json-glib'
  'libtorrent-rasterbar'
  'boost-libs'
  'pam'
  'libcups'
  'ffmpeg'
  'libva'
  'libdrm'
  'glibc'
  'systemd-libs'
  'libglvnd'
  'pango'
  'libpipewire'
  'openssl'
  'libstdc++'
  'libgcc'
  'mesa'
  'libxkbcommon'
  'cairo'
  'hicolor-icon-theme'
)
makedepends=(
  'python'
  'wayland-protocols'
  'vulkan-headers'
  'git'
  'zig>=0.17.0'
  'pkgconf'
  'boost'
  # The RediWM Qt style plugins; Qt apps bring their own Qt at run time.
  'qt5-base'
  'qt6-base'
)
optdepends=(
  'xorg-xwayland: run X11 applications'
  'xdg-desktop-portal-wlr: screen sharing and portal integration'
  'brightnessctl: brightness controls (fallback)'
  'qt5-base: optional Qt 5 style plugin'
  'qt6-base: optional Qt 6 style plugin'
  'cups: local printing service'
)
provides=("rediwm=$pkgver")
conflicts=('rediwm')
source=("rediwm::git+${url}.git#branch=master")
sha256sums=('SKIP')

backup=('etc/rediwm/dm.conf'
        'etc/pam.d/rediwm-greeter'
        'etc/pam.d/rediwm-dm'
        'etc/pam.d/rediwm-dm-autologin')

pkgver() {
  cd "$_pkgname"
  git describe --long --tags --match 'v[0-9]*' |
    sed -E 's/^v//; s/-([0-9]+)-g/.r\1./'
}

build() {
  cd "$_pkgname"
  zig build -Doptimize=ReleaseSafe -j"$(nproc)" \
    -Dinstall-prefix=/usr -Dqt-style=true \
    --prefix "$srcdir/rediwm-build-prefix"
}

package() {
  cd "$_pkgname"

  # Use the upstream installer to stage the complete /usr layout and
  # Arch-specific display-manager integration without touching the host.
  REDIWM_PAM_PROFILE=arch DESTDIR="$pkgdir" \
    sh scripts/install-session-root.sh \
    "$PWD" "$srcdir/rediwm-build-prefix" yes

  # Cursor packs share identical inode data upstream. Flatten hardlinks only
  # in the package staging directory; preserve regular-file bytes and modes.
  python - "$pkgdir/usr/share/icons" <<'PY'
from pathlib import Path
import os
import shutil
import stat
import sys
import tempfile

root = Path(sys.argv[1])
for theme in root.glob("phinger-cursors-*"):
    if theme.is_symlink() or not theme.is_dir():
        continue
    for directory, _, names in os.walk(theme, followlinks=False):
        for name in names:
            path = Path(directory) / name
            info = path.lstat()
            if not stat.S_ISREG(info.st_mode) or info.st_nlink <= 1:
                continue
            fd, temporary = tempfile.mkstemp(prefix=".rediwm-copy-", dir=directory)
            os.close(fd)
            try:
                shutil.copy2(path, temporary, follow_symlinks=False)
                os.replace(temporary, path)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
PY

  install -Dm644 LICENSE-MIT \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}

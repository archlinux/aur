# Maintainer: taxin-404 <taxin404@duck.com>
# Maintainer: LimesKey <arch@limeskey.com>
# Contributor: luohoa97 <luohoa97@users.noreply.github.com>
#
# Repackages the .pkg.tar.zst that release.yml builds from
# packaging/aur/cordial/PKGBUILD and attaches to the GitHub release. Bump it
# after the release exists: packaging/aur/PUBLISHING.md.

pkgname=cordial-bin
pkgver=0.35.3
pkgrel=1
pkgdesc="Run Roblox's official Android build natively (downloaded on first run)"
arch=('x86_64')
url="https://github.com/luohoa97/cordial"
license=('GPL-3.0-or-later AND MIT AND Apache-2.0 AND 0BSD AND BSD-3-Clause')
depends=(
  # Linked: what readelf -d lists for the two main binaries.
  'cairo'
  'glib2'
  'glibc'
  'graphene'
  'gtk4'
  'libadwaita'
  'libgcc'
  'libsoup3'
  'libstdc++'
  'pango'
  'webkitgtk-6.0'
  # Found with dlopen or dlsym at run time, so namcap cannot see them.
  'fontconfig'
  'libglvnd'
  'libpipewire'
  'libxkbcommon'
  'vulkan-icd-loader'
  'wayland'
  'zlib'
  # Owns the icon directories.
  'hicolor-icon-theme'
)
optdepends=(
  'alsa-lib: sound without a sound server'
  'android-tools: copy the Quest build off a headset for Play in VR'
  'bubblewrap: kernel sandbox for plugins'
  'deno: run plugins, which are all off until you allow one'
  'ffmpeg: gameplay recording'
  'gamemode: performance CPU governor while playing'
  'libpulse: sound through PulseAudio'
  'libx11: X11 session support'
  'libxinerama: choose a monitor under X11'
  'mangohud: performance overlay'
  'openxr: Play in VR'
  'org.freedesktop.secrets: keep sign-ins in a keyring instead of a file'
  'vkbasalt: sharpening and anti-aliasing'
)
provides=("cordial=$pkgver")
conflicts=('cordial')
install="$pkgname.install"
# CI's makepkg already stripped the binaries.
options=('!strip' '!debug')
# 0.35.3 is the last release whose file name carries .r0.g<commit>; drop that
# part from the URL at the next bump.
source=("$url/releases/download/v$pkgver/cordial-$pkgver.r0.g7160192-1-$CARCH.pkg.tar.zst")
sha256sums=('c1468cc59e7c1ba6d9442f7b4379331e2b5d725f226d918d077cd2bcfa5a0439')

package() {
  # Only usr/: the artifact's own .PKGINFO, .MTREE and .INSTALL stay behind.
  cp -a "$srcdir/usr" "$pkgdir/"
  mv "$pkgdir/usr/share/licenses/cordial" "$pkgdir/usr/share/licenses/$pkgname"
}

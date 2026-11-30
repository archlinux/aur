# Maintainer: Arkaizn
# pkgver is bumped by .github/workflows/aur-git.yml on every push to main, so the
# AUR shows an update; the real version is computed by pkgver() at build time.
pkgname=cloudframe-git
_pkgname=cloudframe
pkgver=r2.b862ced
pkgrel=1
pkgdesc="AI frame generation (RIFE) and upscaling for Xbox Cloud Gaming on Linux (NVIDIA) - development version"
arch=('any')
url="https://github.com/Arkaizn/cloudframe"
license=('GPL-3.0-or-later')
depends=('python' 'python-gobject' 'python-numpy' 'gtk4' 'libadwaita' 'gamescope'
         'gstreamer' 'gst-plugins-base' 'gst-plugin-pipewire' 'pipewire' 'uv' 'nvidia-utils')
makedepends=('git')
optdepends=('greenlight-bin: Xbox Cloud Gaming client used by default'
            'libnotify: desktop notification when the client fails to start')
provides=("$_pkgname")
conflicts=("$_pkgname")
source=("$_pkgname::git+https://github.com/Arkaizn/cloudframe.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_pkgname"
  # v0.1.0-12-gabc1234 -> 0.1.0.r12.gabc1234; without tags: r123.abc1234
  if git describe --long --tags --abbrev=7 >/dev/null 2>&1; then
    git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

package() {
  cd "$_pkgname"
  install -d "$pkgdir/usr/lib/cloudframe"
  cp -r --no-preserve=ownership cloudframe "$pkgdir/usr/lib/cloudframe/"
  python -m compileall -q -d /usr/lib/cloudframe/cloudframe "$pkgdir/usr/lib/cloudframe/cloudframe"
  install -Dm755 bin/cloudframe "$pkgdir/usr/bin/cloudframe"
  install -Dm644 data/io.github.arkaizn.cloudframe.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 data/io.github.arkaizn.cloudframe.svg -t "$pkgdir/usr/share/icons/hicolor/scalable/apps"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 cloudframe/rife/LICENSE.vsrife -t "$pkgdir/usr/share/licenses/$pkgname"
}

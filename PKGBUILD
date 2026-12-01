# Maintainer: LogicalKarma
# vlc-plugin-pipewire with TEMPORARY fixes for audio artifacts (the "smooth patch"),
# carried until they land upstream. Based on the AUR vlc-plugin-pipewire packaging.
# Contributor: imcb <irismessage@protonmail.com>

_pkgname=vlc-plugin-pipewire
pkgname=vlc-plugin-pipewire-smooth-patch
pkgver='4'
pkgrel=1
pkgdesc="PipeWire audio plugins for VLC - smooth patch: temporary fixes for audio artifacts (pops on start/seek/stop, fizzle from false resampling, drift after pause) until they land upstream"
arch=('x86_64')
url="https://www.remlab.net/vlc-plugin-pipewire/"
license=('GPL-3.0-or-later')
depends=(
    'vlc'
    'pipewire'
)
makedepends=()
checkdepends=()
optdepends=()
provides=()
conflicts=()
source=("vlc-plugin-pipewire-smooth.patch" "https://www.remlab.net/files/${_pkgname}/${_pkgname}-v${pkgver}.tar.xz")
sha256sums=('7ef082591860852d027b1d205f5250034c1283e1e5419ab863947285642e6d5f' '13f19df13800c2a385c2b352299a7a69ccb1812a41bd77816db67f7a65faae8e')

provides+=("vlc-plugin-pipewire=$pkgver")
conflicts+=('vlc-plugin-pipewire')

prepare() {
  # smooth patch: applied by content; skipped once upstream has it
  local _f
  _f=$(grep -rl --include=pipewire.c vlc_pw_stream_set_pause "$srcdir" | head -1)
  [[ -n $_f ]] || { error "pipewire.c not found in the $_pkgname sources"; return 1; }
  if grep -q 'flush: fading out' "$_f"; then
    msg2 "The smooth patch is already in $_pkgname $pkgver - skipping it"
  elif patch --dry-run -s "$_f" < "$srcdir/vlc-plugin-pipewire-smooth.patch" >/dev/null 2>&1; then
    patch -s "$_f" < "$srcdir/vlc-plugin-pipewire-smooth.patch"
    msg2 "Applied the smooth patch to $_f"
  else
    error "The smooth patch does not apply to $_pkgname $pkgver."
    error "Keep the version you have installed until this package is updated."
    return 1
  fi
}

build() {
    cd "${_pkgname}-v$pkgver"
    make
}

package() {
    cd "${_pkgname}-v$pkgver"
    make DESTDIR="$pkgdir/" install
}

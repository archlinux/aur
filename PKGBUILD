pkgname=fuoevolve-bin
pkgver=1.7.2
pkgrel=1
pkgdesc='Open-source cross-platform music player based on FeelUOwn (prebuilt binary)'
arch=('x86_64')
url='https://feeluown.github.io/FuoEvolve/'
license=('GPL-3.0-only')
provides=("fuoevolve=${pkgver}")
conflicts=('fuoevolve')
depends=(
  'gtk3'
  'libx11'
  'libxkbcommon'
  'libsecret'
  'mpv'
  'webkit2gtk-4.1'
  'alsa-lib'
  'pipewire'
  'libpulse'
)
makedepends=('libarchive')
options=('!strip')
_archive="FuoEvolve-${pkgver}-linux-x64.pkg.tar.zst"
source=("${_archive}::https://github.com/feeluown/FuoEvolve/releases/download/${pkgver}/${_archive}")
noextract=("${_archive}")
sha256sums=('0b8d41d8a18b25c6e6351c364c88112b1fba41729a7e657133bba53cd2410ffd')

package() {
  # The upstream release archive is a completed pacman package. Repackage only
  # its installed files; makepkg must generate metadata for fuoevolve-bin itself.
  if ! bsdtar -tf "${srcdir}/${_archive}" | grep -E '^(\./)?\.PKGINFO$' > /dev/null; then
    echo 'Release asset is not a valid Arch package: missing .PKGINFO' >&2
    return 1
  fi

  bsdtar \
    --exclude='.PKGINFO' \
    --exclude='.BUILDINFO' \
    --exclude='.MTREE' \
    --exclude='.INSTALL' \
    --exclude='.CHANGELOG' \
    -xf "${srcdir}/${_archive}" \
    -C "${pkgdir}"

  if [[ ! -d "${pkgdir}/usr" ]]; then
    echo 'Release asset has no usr/ payload' >&2
    return 1
  fi
}

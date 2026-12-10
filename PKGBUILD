# Maintainer: Carl Smedstad <carsme@archlinux.org>
# Contributor: andmars <andreas.marschall @ unitybox.de>
# Contributor: PyroPeter <googlemail.com @ abi1789>
# Contributor: Ivan Shapovalov <intelfx@intelfx.name>

pkgname=hplip-plugin
pkgver=3.26.10
pkgrel=1
pkgdesc="Binary plugin for HPs hplip printer driver library"
arch=(x86_64 aarch64 armv6h armv7h i686)
url="https://developers.hp.com/hp-linux-imaging-and-printing/binary_plugin.html"
license=(LicenseRef-HPLIP-LICENSE)
backup=(var/lib/hp/hplip.state)
# While hplip-plugin requires the version of hplip to match exactly,
# specifying such a requirement breaks the ability to upgrade hplip.
depends=("hplip>=$pkgver")
options=(!debug) # Binary package cannot produce correct debug information
# https://developers.hp.com/hp-linux-imaging-and-printing/plugins
_date=2026-12
source=("$pkgname-$pkgver.run::https://developers.hp.com/sites/default/files/$_date/hplip-$pkgver-plugin.run"
        "$pkgname-$pkgver.run.asc::https://developers.hp.com/sites/default/files/$_date/hplip-$pkgver-plugin.run.asc")
sha256sums=('7d5478ab8acfd225ca1ad1a8852dbf4bb95422f1a302523876cbefc69ccaf774'
            'SKIP')
validpgpkeys=('82FFA7C6AA7411D934BDE173AC69536A2CF3A243') # HPLIP (HP Linux Imaging and Printing) <hplip@hp.com>

# Thank you @Toolybird for the solution
_user_agent="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
DLAGENTS=("https::/usr/bin/curl --user-agent ${_user_agent// /\\ } -qgb '' -fLC - --retry 3 --retry-delay 3 -o %o %u")

prepare() {
  sh "$pkgname-$pkgver.run" --target "$srcdir/$pkgname-$pkgver" --noexec --nox11
}

package() {
  depends+=(libgcc libstdc++ glibc sane libusb-compat)
  optdepends=('libjpeg9: For some sane plugins.')

  cd "$srcdir/$pkgname-$pkgver"

  # Check plugin.spec for installation destination
  local _home=
  set -o pipefail
  _home="$(grep home /etc/hp/hplip.conf | cut -d = -f 2)"
  local _arch
  case "$CARCH" in
    i686) _arch=x86_32 ;;
    armv6h|armv7h) _arch=arm32 ;;
    aarch64) _arch=arm64 ;;
    *) _arch="$CARCH" ;;
  esac
  local _firmware="$pkgdir$_home/data/firmware"
  local _license="$pkgdir$_home/data/plugins"
  local _print="$pkgdir$_home/print/plugins"
  local _scan="$pkgdir$_home/scan/plugins"
  local _fax="$pkgdir$_home/fax/plugins"
  local _sane="$pkgdir/usr/lib/sane"
  local _udev="$pkgdir/usr/lib/udev/rules.d"

  install -Dm644 -t "$_firmware" ./*.fw.gz

  install -Dm644 -t "$_license" ./license.txt
  mkdir -p "$pkgdir/usr/share/licenses/$pkgname"
  ln -srf "$_license/license.txt" -t "$pkgdir/usr/share/licenses/$pkgname"

  find . -maxdepth 1 -mindepth 1 -type f \( -name "lj-$_arch.so" -o -name "ij-$_arch.so" -o -name "hbpl1-$_arch.so" \) \
    -exec install -Dm755 -t "$_print" {} +

  find . -maxdepth 1 -mindepth 1 -type f -name "bb_*-$_arch.so" \
    -exec install -Dm755 -t "$_scan" {} +

  find . -maxdepth 1 -mindepth 1 -type f -name "fax_*-$_arch.so" \
    -exec install -Dm755 -t "$_fax" {} +

  local _so
  for _so in "$pkgdir/$_home/"*"/plugins/"*-$_arch.so
  do
    ln -srf "$_so" "${_so%-$_arch.so}.so"
  done

  find . -maxdepth 1 -mindepth 1 -type f \( -name "libsane-*-$_arch.so*" -o -name "hpgt2500_*-$_arch.so"  \) \
    -exec install -Dm755 -t "$_sane" {} +

  local _soname _sofile
  for _so in "$_sane/"*.so*
  do
    case "$_so" in
      $_sane/libsane-*-$_arch.so.*)
        _sofile="$(basename "$_so")"
        # libsane.so.1
        _soname="$(readelf -d "$_so" | sed -n -E '/SONAME/ s/.*\[(.+)\]/\1/p')"
        # libsane-<model>.so.1
        _sofile="${_sofile%-$_arch.so.*}${_soname##libsane}"
        ln -srf "$_so" "$_sane/$_sofile"
        ln -srf "$_sane/$_sofile" "${_so%-$_arch.so*}.so"
        ;;
      $_sane/*-$_arch.so) ln -srf "$_so" "${_so%-$_arch.so}.so" ;;
      *) echo "WARN: Unknown sane plugin ${_so##$_sane}, ignoring." ;;
    esac
  done

  # The udev rules matches devices for
  #   HP ScanJet Pro 2000 s1 03f0:5905
  #   HP ScanJet Pro 2500 f1 03f0:6005
  # And disable their USB auto suspend feature.
  # find . -maxdepth 1 -mindepth 1 -type f -name "*.rules" \
  #   -exec install -Dm755 -t "$_udev" {} +

  install -Dm644 -t "$pkgdir$_home" ./plugin.spec

  install -Dm644 /dev/stdin "$pkgdir/var/lib/hp/hplip.state" << EOF
[plugin]
installed = 1
eula = 1
version = $pkgver
EOF
}

# Note: to check the install, perform: hp-diagnose_plugin

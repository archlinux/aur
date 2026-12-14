# Maintainer: realazizk <https://github.com/realazizk>
# The release packages, built and attested by GitHub Actions; verify one with:
#   gh attestation verify omastation-$pkgver-$_rel-<level>.pkg.tar.zst -R realazizk/omastation

pkgname=omastation-bin
_pkgname=omastation
pkgver=0.1.2
_rel=1
pkgrel=1
pkgdesc="RDP server for your Hyprland desktop"
arch=(x86_64)
url="https://github.com/realazizk/omastation"
license=(MIT)
depends=(binutils fuse3 gcc gsm hyprland jq libfdk-aac libpipewire libva libxkbcommon mesa openssl opus pam pkgconf vulkan-icd-loader)
optdepends=('openh264: H.264 in software without a VA-API GPU (NVIDIA, virtual machines)'
            'pipewire: audio to the client, the client microphone as a source (with wireplumber)'
            'ufw: firewall profile for port 3389 (TCP and UDP)')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=(etc/ufw/applications.d/omastation)
options=(!debug !strip)
install=$pkgname.install
source=(
  "$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v2.pkg.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64_v2.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v3.pkg.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64_v3.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v4.pkg.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64_v4.pkg.tar.zst"
)
noextract=(
  "$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v2.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v3.pkg.tar.zst"
  "$_pkgname-$pkgver-$_rel-x86_64_v4.pkg.tar.zst"
)
# Updated on each release by packaging/aur/publish.sh (updpkgsums).
sha256sums=('ec326ac87fa48a9a27e5105bfa25113b8d3d12b095c28872ced1735b5f58e074'
            '6a1ca5ddfe76bbaa2fcf7a4460c0358e33ca551d15d40daad0fce97f6ba535b7'
            'cf66340c5545c8fcc7bc68bec32454bddfd733cc6fc0ea45479ba0d972a52982'
            '5a46b9f5f0c25de882ecb9da6370972d891602abedf24c0be2e18ddb880ba3b0')

# Pick the highest x86-64 microarchitecture level glibc's loader says this CPU supports.
# Set OMASTATION_CPU (x86_64, x86_64_v2, x86_64_v3, or x86_64_v4) to override.
_cpu_level() {
  [ -n "${OMASTATION_CPU:-}" ] && { echo "$OMASTATION_CPU"; return; }
  case $(LC_ALL=C /usr/lib/ld-linux-x86-64.so.2 --help 2>/dev/null) in
    *"x86-64-v4 (supported"*) echo x86_64_v4 ;;
    *"x86-64-v3 (supported"*) echo x86_64_v3 ;;
    *"x86-64-v2 (supported"*) echo x86_64_v2 ;;
    *) echo x86_64 ;;
  esac
}

package() {
  local cpu archive
  cpu=$(_cpu_level)
  archive="$_pkgname-$pkgver-$_rel-$cpu.pkg.tar.zst"
  if [ ! -f "$srcdir/$archive" ]; then
    error "Unknown OMASTATION_CPU=$cpu (expected x86_64, x86_64_v2, x86_64_v3, or x86_64_v4)"
    return 1
  fi
  msg2 "Installing $cpu build"
  bsdtar -xf "$srcdir/$archive" -C "$pkgdir" --exclude '.*'
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}

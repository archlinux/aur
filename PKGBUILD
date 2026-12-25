# Maintainer: realazizk <https://github.com/realazizk>
# The release packages, built and attested by GitHub Actions; verify one with:
#   gh attestation verify omastation-$pkgver-$_rel-<level>.pkg.tar.zst -R realazizk/omastation

pkgname=omastation-bin
_pkgname=omastation
pkgver=0.1.3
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
sha256sums=('b668e54f7bcd91b01c52548f85e6dcab7e5c66866d9e1dd6b7a669bf4702437a'
            '235179e683373203256d2b21c785806ad26bf76cb75f92a19a71ff181ba6fcde'
            '7bf15fee80ba420b7dd979340744d0f7277f3e59c73f8776104d6bfea4dd1ad6'
            '76bc8dec5e64a0a4388c1d60ee08d3447414d71f58671c8aee6dad16913b3f17')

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

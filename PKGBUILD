# Maintainer: realazizk <https://github.com/realazizk>

pkgname=omastation-git
_pkgname=omastation
pkgver=0.1.0.r0.g0000000
pkgrel=1
pkgdesc="RDP server for your Hyprland desktop (latest main)"
arch=(x86_64)
url="https://github.com/realazizk/omastation"
license=(MIT)
# gcc, pkgconf, binutils: the Hyprland plugin is rebuilt after every Hyprland update.
depends=(binutils fuse3 gcc gsm hyprland jq libfdk-aac libpipewire libva libxkbcommon mesa openssl opus pam pkgconf vulkan-icd-loader)
# openh264: its headers; the library is loaded at run time when installed.
makedepends=(git openh264 vulkan-headers 'zig>=0.17' 'zig<0.18')
optdepends=('openh264: H.264 in software without a VA-API GPU (NVIDIA, virtual machines)'
            'pipewire: audio to the client, the client microphone as a source (with wireplumber)'
            'ufw: firewall profile for port 3389 (TCP and UDP)')
provides=("$_pkgname=${pkgver%%.r*}")
conflicts=("$_pkgname")
backup=(etc/ufw/applications.d/omastation)
# Not stripped: a panic's trace needs the binary's DWARF.
options=(!debug !strip)
install=$pkgname.install
source=("$_pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd $_pkgname
  local d
  if d=$(git describe --long --tags --abbrev=7 --match 'v*' 2>/dev/null); then
    echo "$d" | sed 's/^v//;s/-\([0-9]*\)-g/.r\1.g/'
  else
    printf '0.0.0.r%s.g%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

# Zig builds for the exact CPU by default; build for the highest x86-64 level glibc's loader
# says this machine supports instead (override with OMASTATION_CPU).
_cpu_level() {
  [ -n "${OMASTATION_CPU:-}" ] && { echo "$OMASTATION_CPU"; return; }
  case $(LC_ALL=C /usr/lib/ld-linux-x86-64.so.2 --help 2>/dev/null) in
    *"x86-64-v4 (supported"*) echo x86_64_v4 ;;
    *"x86-64-v3 (supported"*) echo x86_64_v3 ;;
    *"x86-64-v2 (supported"*) echo x86_64_v2 ;;
    *) echo x86_64 ;;
  esac
}

build() {
  cd $_pkgname
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build -Doptimize=ReleaseSafe -Dcpu="$(_cpu_level)"
  sh plugin/build.sh plugin "$srcdir/omastation-plugin.so"
}

package() {
  local p=$_pkgname/packaging/omastation
  install -Dm755 $_pkgname/zig-out/bin/omastation "$pkgdir/usr/bin/omastation"
  install -Dm644 $p/omastation.service "$pkgdir/usr/lib/systemd/user/omastation.service"
  install -Dm644 $p/omastation-helper@.service "$pkgdir/usr/lib/systemd/system/omastation-helper@.service"
  install -Dm755 $p/omastation-recover "$pkgdir/usr/lib/omastation/omastation-recover"
  install -Dm755 omastation-plugin.so "$pkgdir/usr/lib/omastation/omastation-plugin.so"
  install -Dm755 $_pkgname/plugin/build.sh "$pkgdir/usr/lib/omastation/omastation-plugin-build"
  install -Dm644 $_pkgname/plugin/omastation-plugin.cpp "$pkgdir/usr/share/omastation/plugin/omastation-plugin.cpp"
  install -Dm644 $p/omastation-plugin.hook "$pkgdir/usr/share/libalpm/hooks/omastation-plugin.hook"
  install -Dm644 $p/omastation-ufw.hook "$pkgdir/usr/share/libalpm/hooks/omastation-ufw.hook"
  install -Dm644 $p/omastation.ufw "$pkgdir/etc/ufw/applications.d/omastation"
  install -Dm644 $_pkgname/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# Maintainer: Colin Keenan <colinnkeenan at gmail dot com>

pkgname=winapps-git
pkgver=r939.a8daa90
pkgrel=3
pkgdesc="Run Windows applications (including Microsoft 365) on Linux as if they were native, using a Windows VM and FreeRDP RemoteApp"
arch=(any)
url="https://github.com/winapps-org/winapps"
license=(AGPL-3.0-or-later)
depends=(
  bash
  curl
  dialog
  'freerdp>=2:3.32.0'   # 3.32 added RemoteApp support to the Wayland-capable SDL client
  git
  iproute2
  libnotify
  openbsd-netcat
  procps-ng
  util-linux
)
makedepends=(git)
optdepends=(
  'winapps-libvirt-vm: create the Windows 11 libvirt/KVM virtual machine for you'
  'freerdp-winapps: replaces freerdp, with RemoteApp window fixes for Store (UWP) applications'
  'libvirt: run Windows in a libvirt/KVM virtual machine'
  'qemu-desktop: run Windows in a libvirt/KVM virtual machine'
  'virt-manager: create and manage the Windows virtual machine'
  'docker: run Windows in a Docker container'
  'docker-compose: run Windows in a Docker container'
  'podman: run Windows in a Podman container'
  'podman-compose: run Windows in a Podman container'
)
provides=(winapps)
conflicts=(winapps)
install=$pkgname.install
source=(
  "winapps::git+https://github.com/winapps-org/winapps.git"
  winapps-launch-guard.sh
)
sha256sums=('SKIP'
            'fa549e01da8adc7fe09263294fc29d3da0214f03ddce87b51f6f847887010cef')

pkgver() {
  cd winapps
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

# Fail the build loudly if upstream changes a line this package has to adjust.
_expect() { # _expect <count> <fixed string> <file>
  local n
  n=$(grep -cF -- "$2" "$3" || true)
  if [[ $n -ne $1 ]]; then
    echo "ERROR: expected $1 line(s) containing '$2' in $3, found $n." >&2
    echo "       Upstream changed; the PKGBUILD's prepare() needs updating." >&2
    return 1
  fi
}

prepare() {
  cd winapps
  local s=setup.sh

  # Upstream's installer assumes it lives in a git checkout under the user's
  # ~/.local/bin (or /usr/local/bin) and that 'winapps' sits next to the
  # launchers it writes. Point it at the packaged copy instead. These are the
  # same adjustments upstream makes for its own Nix package
  # (packages/winapps/setup.patch).

  # 1. The source tree is the packaged one.
  _expect 1 'readonly SYS_SOURCE_PATH="${SYS_BIN_PATH}/winapps-src"' $s
  _expect 1 'readonly USER_SOURCE_PATH="${USER_BIN_PATH}/winapps-src"' $s
  sed -i \
    -e 's|^readonly SYS_SOURCE_PATH=.*|readonly SYS_SOURCE_PATH="/usr/share/winapps"|' \
    -e 's|^readonly USER_SOURCE_PATH=.*|readonly USER_SOURCE_PATH="/usr/share/winapps"|' $s

  # 2. Never clone or update the source: pacman owns it.
  _expect 1 '    if [[ ! -d "$SOURCE_PATH" ]]; then' $s
  _expect 1 'git clone --recurse-submodules' $s
  _expect 1 '$SUDO git -C "$SOURCE_PATH" pull' $s
  sed -i '/^    if \[\[ ! -d "\$SOURCE_PATH" \]\]; then$/,/^    fi$/d' $s

  # 3. Launchers and .desktop files call the packaged /usr/bin/winapps, and the
  #    uninstaller looks for that path when removing them.
  _expect 4 '${BIN_PATH}/winapps ' $s
  _expect 2 'grep -l -d skip "${BIN_PATH}/winapps"' $s
  sed -i \
    -e 's|\${BIN_PATH}/winapps windows|/usr/bin/winapps windows|g' \
    -e 's|\${BIN_PATH}/winapps \${1}|/usr/bin/winapps ${1}|g' \
    -e 's|grep -l -d skip "\${BIN_PATH}/winapps"|grep -l -d skip "/usr/bin/winapps"|' $s

  # 4. Do not link winapps/winapps-setup into the user's bin directory: that
  #    would shadow /usr/bin/winapps and bypass its launch guard.
  _expect 2 '$SUDO ln -sf "${SOURCE_PATH}/' $s
  sed -i '/^\s*\$SUDO ln -sf "\${SOURCE_PATH}\//d' $s

  # 5. '--add-apps' checks for an installation by looking for files that only a
  #    by-hand install has. Look for the per-user/system data directory instead.
  _expect 1 'if [[ -f "${USER_BIN_PATH}/winapps" && -d "${USER_SOURCE_PATH}/winapps" ]]; then' $s
  _expect 1 'if [[ -f "${SYS_BIN_PATH}/winapps" && -d "${SYS_SOURCE_PATH}/winapps" ]]; then' $s
  sed -i \
    -e 's|if \[\[ -f "\${USER_BIN_PATH}/winapps" && -d "\${USER_SOURCE_PATH}/winapps" \]\]; then|if [[ -d "${USER_APPDATA_PATH}/apps" ]]; then|' \
    -e 's|if \[\[ -f "\${SYS_BIN_PATH}/winapps" && -d "\${SYS_SOURCE_PATH}/winapps" \]\]; then|if [[ -d "${SYS_APPDATA_PATH}/apps" ]]; then|' $s

  # 6. Do not tell users to delete the packaged files by hand.
  _expect 1 'rm -r ${SOURCE_PATH}' $s
  sed -i '/rm -r \${SOURCE_PATH}/d' $s

  # Verify the result.
  _expect 0 'git clone' $s
  _expect 0 'git -C' $s
  _expect 0 '$SUDO ln -sf "${SOURCE_PATH}/' $s
  _expect 6 '/usr/bin/winapps' $s
  bash -n $s
  bash -n bin/winapps

  # 7. On Wayland, use FreeRDP's SDL client (a native Wayland client) for
  #    application windows too. Upstream only does so for the full desktop
  #    session and runs applications through the X11 client under XWayland.
  #    Setting FREERDP_COMMAND in winapps.conf still overrides this.
  _expect 1 'if [ "$1" = "windows" ] && [ "$XDG_SESSION_TYPE" = "wayland" ]; then' bin/winapps
  sed -i 's|if \[ "\$1" = "windows" \] && \[ "\$XDG_SESSION_TYPE" = "wayland" \]; then|if [ "$XDG_SESSION_TYPE" = "wayland" ]; then|' bin/winapps
  _expect 1 'if [ "$XDG_SESSION_TYPE" = "wayland" ]; then' bin/winapps
  bash -n bin/winapps

  # The launcher finds its bundled app definitions and icon relative to its
  # own location; make sure it still does, since package() relies on it.
  _expect 3 '${SCRIPT_DIR_PATH}/../apps/' bin/winapps
  _expect 1 '${SCRIPT_DIR_PATH}/../docs/readme/winapps.svg' bin/winapps
}

package() {
  cd winapps
  local share="$pkgdir/usr/share/winapps"

  install -d "$share"
  cp -R --no-preserve=ownership apps install oem "$share/"
  install -Dm755 bin/winapps "$share/bin/winapps"
  install -Dm755 setup.sh "$share/setup.sh"
  install -Dm644 compose.yaml "$share/compose.yaml"
  install -Dm644 docs/readme/winapps.svg "$share/docs/readme/winapps.svg"
  chmod -R u=rwX,go=rX "$share"

  # /usr/bin/winapps is the launch guard, which runs the upstream launcher.
  install -Dm755 "$srcdir/winapps-launch-guard.sh" "$pkgdir/usr/bin/winapps"
  # A wrapper rather than a symlink, so the installer sees its real location.
  install -d "$pkgdir/usr/bin"
  printf '%s\n' '#!/usr/bin/env bash' 'exec /usr/share/winapps/setup.sh "$@"' > "$pkgdir/usr/bin/winapps-setup"
  chmod 755 "$pkgdir/usr/bin/winapps-setup"

  # Keep upstream's layout (README.md next to docs/) so the links between the
  # setup guides and their screenshots keep working.
  local doc="$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 README.md -t "$doc/"
  install -Dm644 docs/docker.md docs/libvirt.md -t "$doc/docs/"
  cp -R --no-preserve=ownership docs/libvirt_images "$doc/docs/"
  chmod -R u=rwX,go=rX "$doc"
  # The guides link to ../oem/* and ../compose.yaml.
  ln -s ../../winapps/oem "$doc/oem"
  ln -s ../../winapps/compose.yaml "$doc/compose.yaml"
  install -Dm644 LICENSE.md COPYRIGHT.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}

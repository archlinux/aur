# Maintainer: Victor Coscrato <vcoscrato@users.noreply.github.com>

pkgname=speshell-git
pkgver=r40.g7181a40
pkgrel=1
pkgdesc="A desktop shell for Wayland: a bar and its panels, a launcher, and animated themes"
arch=('x86_64')
url="https://github.com/vcoscrato/speshell"
license=('MIT' 'LicenseRef-Slint-Royalty-free-2.0')
depends=(
  'bash'
  'bluez'
  'coreutils'
  'curl'
  'diffutils'
  'fontconfig'
  'gcc-libs'
  'glibc'
  'jq'
  'libglvnd'
  'libxkbcommon'
  'networkmanager'
  'pam'
  'pipewire'
  'pipewire-pulse'
  'polkit'
  'pyalpm'
  'python'
  'sudo'
  'systemd'
  'upower'
  'util-linux'
  'wayland'
  'wireplumber'
  'xdg-utils'
)
makedepends=('cargo' 'git')
# Cargo strips the release binary, so a debug package would hold nothing.
options=('!debug')
optdepends=(
  'hyprland: workspaces in the bar, the Displays panel, and turning the displays off on idle'
  'hyprshutdown: closing apps gracefully on logging out of Hyprland'
  'tailscale: Tailscale in the Network panel'
  'paru: AUR packages in speshell system (or yay)'
  'power-profiles-daemon: the system power profile following the power mode'
  'greetd: the login screen'
  'matugen: theming other apps from the Speshell palette'
  'openconnect: OpenConnect VPN logins'
  'libsecret: remembering VPN passwords in the keyring'
  'grim: screenshot, copy text, and scan code tools'
  'hyprpicker: pick color tool'
  'slurp: area selection for the screenshot, copy text, record, and scan code tools'
  'swappy: annotating screenshots'
  'tesseract: copy text tool (with a tesseract-data package per language)'
  'wf-recorder: record tool'
  'whisper-cpp: dictation tool, its speech server'
  'wl-clipboard: the tools copying what they capture'
  'wtype: dictation tool, typing the text'
  'zbar: scan code tool'
)
provides=('speshell')
conflicts=('speshell')
source=("speshell::git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd speshell
  printf 'r%s.g%s' \
    "$(git rev-list --count HEAD)" \
    "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd speshell
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd speshell
  # The binary finds its themes, icons, and scripts where package() puts shell/.
  # Keep the absolute path to Slint's generated Rust out of the executable.
  SPESHELL_DIR=/usr/share/speshell cargo rustc --bin speshell --release --locked --offline \
    -- --remap-path-prefix="$srcdir/speshell=."
}

package() {
  cd speshell

  install -Dm755 target/release/speshell "$pkgdir/usr/bin/speshell"
  install -d "$pkgdir/usr/share/speshell"
  cp -r shell/. "$pkgdir/usr/share/speshell/"
  ln -s ../share/speshell/greeter/speshell-greeter "$pkgdir/usr/bin/speshell-greeter"

  install -Dm644 README.md "$pkgdir/usr/share/doc/speshell/README.md"
  install -Dm644 docs/MadeWithSlint-logo-whitebg.png -t "$pkgdir/usr/share/doc/speshell/docs"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 LICENSES/LicenseRef-Slint-Royalty-free-2.0.md -t "$pkgdir/usr/share/licenses/$pkgname"
  ln -s "../../licenses/$pkgname" "$pkgdir/usr/share/doc/speshell/LICENSES"
  ln -s LICENSES/LICENSE "$pkgdir/usr/share/doc/speshell/LICENSE"
  install -Dm644 shell/icons/tabler/LICENSE \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE.tabler-icons"

  install -Dm644 packaging/speshell.service "$pkgdir/usr/lib/systemd/user/speshell.service"
  install -Dm644 -t "$pkgdir/usr/lib/systemd/system" packaging/speshell-greeter-theme@.{path,service}
  install -Dm755 packaging/speshell-greeter-theme.generator \
    "$pkgdir/usr/lib/systemd/system-generators/speshell-greeter-theme"

  # The login screen's account, declared as greetd declares it so that it exists before
  # greetd is installed, and its one writable directory, owned by it.
  install -d "$pkgdir"/usr/lib/{sysusers,tmpfiles}.d
  echo 'u greeter - "greetd greeter user" - /bin/bash' >"$pkgdir/usr/lib/sysusers.d/speshell.conf"
  echo 'd /var/lib/speshell/greeter 0755 greeter greeter -' >"$pkgdir/usr/lib/tmpfiles.d/speshell.conf"
}

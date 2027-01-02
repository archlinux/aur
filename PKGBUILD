# Maintainer: VanillaGreen <brad@vanillagreen.com>
#
# The development package, built from main. docs/architecture/distribution.md
# states the rules scripts/check-packaging.js enforces on
# this file and on ../vgshell/PKGBUILD. makepkg rewrites pkgver from pkgver().

pkgname=vgshell-git
pkgver=0.1.4.r1371.g887bd8a
pkgrel=1
pkgdesc='Desktop shell for Hyprland, built on Quickshell (development version)'
arch=('any')
url='https://github.com/vanillagreencom/vgshell'
license=('MIT AND OFL-1.1 AND ISC AND Apache-2.0 AND CC-BY-SA-4.0')
depends=(
  'greetd'
  'glibc'
  'vgshell-quickshell>=0.3.2.r7.g2b4501a-6'
  'hyprland>=0.57.0'
  'bash'
  'coreutils'
  'util-linux'
  'nodejs>=18'
  'python'
  'libxkbcommon'
  'xkeyboard-config'
  'git'
  'bubblewrap'
  'curl'
  'dbus'
  'fd'
  'ffmpeg'
  'file'
  'fontconfig'
  'fzf'
  'gawk'
  'glib2'
  'gpu-screen-recorder'
  'grim'
  'gum'
  'imagemagick'
  'iproute2'
  'kendex-bin'
  'less'
  'libnotify'
  'libpulse'
  'libsecret'
  'mise'
  'networkmanager'
  'pipewire'
  'pipewire-audio'
  'playerctl'
  'procps-ng'
  'qrencode'
  'rclone'
  'sed'
  'slurp'
  'systemd'
  'tesseract'
  'tesseract-data-eng'
  'vsys'
  'wireplumber'
  'wl-clipboard'
  'wtype'
  'xdg-desktop-portal-gnome'
  'xdg-desktop-portal-gtk'
  'xdg-desktop-portal-hyprland'
  'xdg-terminal-exec'
  'xdg-utils'
)
optdepends=(
  'pacman-contrib: check for Arch system updates'
  'pacman: read Arch restart rules'
  'hyprpm: turn layer glass on or off in the Windows plugin'
  'cpio: install layer glass in the Windows plugin'
  'cmake: install layer glass in the Windows plugin'
  'pkgconf: install layer glass in the Windows plugin'
  'gcc: install layer glass in the Windows plugin'
  'chromium: browser features in the bar and Jarvis'
  'uv: Jarvis local voice model setup'
  'ollama-cuda: a local AI model for Jarvis'
  'agent-browser-bin: Jarvis browser actions'
  'wlrctl: Jarvis desktop input'
  'ttfx: animates the Screensaver text art'
  'upower: reads battery state and controls charging limits in the Power plugin'
  'power-profiles-daemon: switches the power profile in the Power plugin'
  'hdparm: lets idle hard disks stop spinning in the Power plugin'
  'iw: checks whether the Wi-Fi card can run a hotspot in the Network plugin'
  'dnsmasq: gives devices on the hotspot an address in the Network plugin'
  'bandwhich: See all network traffic in the Network Traffic plugin'
  'libcap: check and allow traffic capture in the Network Traffic plugin'
  'btop: all processes and system readings from the System monitor panel'
  'claude-code: sign in to Claude Code and use its account as the Jarvis AI model'
  'openai-codex: sign in to Codex and use its account as the Jarvis AI model'
  'voxtype-bin>=2.0.0: Voice dictation and Jarvis local voice'
  'tmux: several Jarvis coding tasks at once'
  'ydotool: Jarvis pointer fallback with an already running input service'
  'bluez-utils: bluetoothctl, the Bluetooth pairing agent that answers pairing prompts'
  'bluez: the Bluetooth service the Bluetooth plugin connects your devices through'
  'snapper: a snapshot before the update pipeline changes packages'
  'timeshift: a snapshot before the update pipeline changes packages, without snapper'
  'sudo: package installs and the browser policy writer in floating TUIs'
  'nvidia-utils: verifies a selected Jarvis CUDA local voice tier'
  'ddcutil: brightness of external displays in the Displays plugin'
  'brightnessctl: brightness of a laptop built-in display in the Displays plugin'
  'cronie: crontab, which schedules automations where no systemd user manager answers'
  'uwsm: the Hyprland (uwsm-managed) session the login screen starts first'
  'xorg-xinit: startx, for X11 sessions on the login screen'
  'polkit: pkexec, so applications can ask for administrator access'
  'passt: connects a second Tailscale network'
  'tailscale: the Tailscale plugin'
  'openssh: Connect in terminal in the Tailscale plugin'
  'nm-connection-editor: adds and changes VPN profiles in NetworkManager'
  'networkmanager-openvpn: connects and imports OpenVPN profiles in the VPN plugin'
  'cups: the printing service, which the Printers plugin lists, finds and changes printers through'
  'cups-pk-helper: adds, removes and changes printers in the Printers plugin'
  'ipp-usb: finds printers connected by USB in the Printers plugin'
  'imv: opens a saved screenshot from its Capture notification'
  'satty: edits a saved screenshot from its Capture notification'
  'mpv: plays a saved recording from its Capture notification'
  'ki18n: finds your time zone when Clock uses Automatic'
  'google-chrome: opens a calendar day in a Google Chrome profile'
  'brave-bin: opens a calendar day in a Brave profile'
  'vivaldi: opens a calendar day in a Vivaldi profile'
  'microsoft-edge-stable-bin: opens a calendar day in a Microsoft Edge profile'
  'inotify-tools: notices when a copy starts in the Local Sync plugin'
  'rsync: runs the sync jobs that copy with rsync in the Local Sync plugin'
  'unison: runs the two-way sync jobs that use Unison in the Local Sync plugin'
  'avahi: finds TVs on the network for Screen mirroring'
  'cast-helper: shares your screen with Google Cast TVs'
  'doubletake: shares your screen with AirPlay TVs'
  'uxplay: receives AirPlay on this computer'
)
makedepends=('git' 'qt6-shadertools')
install=vgshell-git.install

# REVISIT(D123): AUR helpers need the standard VCS source to track main.
source=("vgshell::git+https://github.com/vanillagreencom/vgshell.git#branch=main")
sha256sums=('SKIP')

# The tree's own version judge names the version, so the package and
# `vgshell --version` in the checkout print the same X.Y.Z.r<N>.g<hash>.
pkgver() {
  local out
  cd "$srcdir/vgshell"
  out="$(./bin/vgshell --version)" || return 1
  out="${out#vgshell }"
  if [[ ! $out =~ ^[0-9]+\.[0-9]+\.[0-9]+\.r[0-9]+\.g[0-9a-f]+$ ]]; then
    printf 'vgshell-git: refused: pkgver=%s\n' "$out" >&2
    return 1
  fi
  printf '%s\n' "$out"
}

# The package ships the shader packs this compiles, never the committed
# ones, so a source review needs only the .frag files, qsb and this one
# command. The judge compiles every pack git tracks under shell/ and fails
# on a pack it has no row for, or with no qsb (exit 77).
build() {
  cd "$srcdir/vgshell"
  python3 scripts/check-voiceorb-shader.py --write
}

package() {
  cd "$srcdir/vgshell"
  DESTDIR="$pkgdir" PREFIX=/usr SYSCONFDIR=/etc ./packaging/install-system.sh
}

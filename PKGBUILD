# Maintainer: Robert Holak <rholak@users.noreply.github.com>
#
# whelk-shell: the Omarchy shell and plugin system, repackaged for a
# stock Arch Linux + Hyprland desktop.
#
# What this package does:
#   - installs shell/, bin/, default/, themes/, icons/, config/, install/ and
#     version under /usr/share/omarchy, with the omarchy-* commands in /usr/bin
#   - installs default/fonts/omarchy/omarchy.ttf to /usr/share/fonts/omarchy
#   - ships whelk, a front end to the omarchy command, and whelk-session, the
#     Hyprland autostart entry point
#
# What this package deliberately does NOT do:
#   - nothing is changed that another desktop or the system relies on; the only
#     file in /etc is the lock screen's own PAM file
#   - no libalpm hooks, no polkit actions, no systemd units
#   - no migrations/ tree, so omarchy-migrate has nothing to run
#   - no boot stack, no keyring, no omarchy-settings
#   - no automatic rewriting of user config files; commands that write them
#     (omarchy-refresh-config, omarchy-theme-set-<app>) run only when invoked
#
# Source: the pinned upstream release tag. Set OMARCHY_SRC=/path/to/checkout to
# build from a local source tree instead.

pkgname='whelk-shell'
_tag='v4.6.3'
_commit='470ba00c2fc246eaa5903863d9a81c48225687e1'
pkgver="${_tag#v}"
pkgrel=5
pkgdesc='Omarchy shell and plugin system for a stock Arch Linux + Hyprland desktop'
arch=('x86_64' 'aarch64')
url='https://github.com/omacom/omarchy'
license=('MIT' 'BSD-3-Clause') # BSD-3-Clause: ALSA profiles in default/alsa
# Shares /usr/share/omarchy and /usr/bin/omarchy-* with the upstream packages.
conflicts=('omarchy' 'omarchy-dev' 'omarchy-settings' 'omarchy-settings-dev')
provides=('omarchy')
options=('!debug')
install='whelk-shell.install'
backup=('etc/pam.d/omarchy-lock-password')

depends=(
  'bash'
  'hyprland'
  'quickshell'
  'qt6-imageformats' # webp wallpapers in theme backgrounds
  'xdg-desktop-portal-hyprland'
  'pipewire'
  'wireplumber'
  'gnome-keyring'
  'gum'
  'imagemagick' # draws a background for themes without one
  'jq'
  'git'
  'perl' # shell/services/scan-plugins
  'python-gobject' # idle inhibitor helper
  'xdg-utils' # default browser and file manager
  'socat' # omarchy-shell IPC fast path
  'inotify-tools' # plugin hot-reload watcher (inotifywait)
  'pacman-contrib' # checkupdates for the update-availability plugin
  'fakeroot' # used by checkupdates
  'dconf' # saves and restores the GTK settings that themes change
  'ttf-jetbrains-mono-nerd'
  'uwsm' # uwsm-app starts almost everything the menu and bar launch
  'xdg-terminal-exec' # terminal launcher used by the menu and keybindings
)

optdepends=(
  'whelk-backgrounds: wallpapers for every theme'
  'foot: terminal (or alacritty, ghostty, kitty)'
  'nautilus: file manager (or any other)'
  'grim: text and QR capture'
  'slurp: select an area to record or read text and QR codes from'
  'omasnap: take screenshots and draw on them'
  'hyprpicker: color picker, and freezes the screen while selecting'
  'wl-clipboard: clipboard history'
  'gpu-screen-recorder: screen recording'
  'ffmpeg: transcoding and recordings'
  'tesseract-data-eng: capture text from the screen'
  'zbar: read QR codes from the screen'
  'hyprsunset: night light'
  'brightnessctl: brightness keys'
  'libpulse: volume keys'
  'networkmanager: network panel and Wi-Fi'
  'bluez-utils: Bluetooth panel'
  'upower: battery panel'
  'power-profiles-daemon: power profiles'
  'fwupd: firmware updates'
  'fzf: package picker in the Install menu'
  'btop: activity monitor'
  'fastfetch: About window'
  'inxi: hardware details in whelk debug'
  'expac: package list in whelk debug'
)

makedepends=('python-fonttools' 'librsvg')

_osaka='bc18781cdd0102f86cbc3e82c6bd6d420c8025b9' # Osaka Jade moved out of Omarchy to its own repo
_osakaurl="https://raw.githubusercontent.com/omacom/omarchy-osaka-jade-theme/${_osaka}"

source=('adapt.py'
        'blocked.txt'
        'env'
        'fonts.conf'
        'keep-settings'
        'lock-before-suspend'
        'locked-elsewhere'
        'unavailable'
        'omarchy-dns'
        'omarchy-doctor'
        'omarchy-launch-files'
        'omarchy-launch-files-cwd'
        'omarchy-lock-password.pam'
        'omarchy-update-firmware'
        'whelk'
        'whelk-session'
        'omarchy-update'
        'brand.py'
        'whelk.svg'
        'logo.txt'
        'icon.txt'
        "osaka-jade--colors.toml::${_osakaurl}/colors.toml"
        "osaka-jade--icons.theme::${_osakaurl}/icons.theme"
        "osaka-jade--neovim.lua::${_osakaurl}/neovim.lua"
        "osaka-jade--vscode.json::${_osakaurl}/vscode.json"
        "osaka-jade--preview.png::${_osakaurl}/preview.png"
        "osaka-jade--LICENSE::${_osakaurl}/LICENSE")
sha256sums=('9b07ab7a65beda8f91f6d72d4c33838c3ad6106e84ccdc9bac4ccd9dfba11fcb'
            'ab00621a053392d695d0a4ebcad6522355126efbc25d142bd0e7debe305a8420'
            'df031b6a9d07dbbf16b3ace7aecf6a84b1473eb256d016ea10ffe3c3bcbca855'
            '9595d378965c6c8b4c7d744a2281a3454a7f3c51d25b98e4d6ab073ab2a9525a'
            'e00c699d41252a947d5c057c3bbebb50638a0c89563f963b8cebed521dc5469c'
            '1ee4287d20a11a23e85bf380d3687865787faeefed076825a2d9b08442e06d22'
            'f88fd14ed4b75903508ed58d40c8f4a19631f43a35d3336b1113f99a807413c3'
            '60a0a3ddceffa6fec36e22ff53b4a898fcce2a2a162503b17d715f0f14bb3ca0'
            'b2e7d6341cb8d2c9d9a90839378cdf9318c71e2ad80937686a6a5a1d1d041925'
            '9bd73c9a3a4a8d77fbfeec1b5cb72bd751d49cfa595291d07a09cac2fd823226'
            '66f5d3c973e6c8a25fd43b5492b6bb0e9ef1585862cd681e9f1bd44aadcafef0'
            'f3e5b8ba3018ea61e921553ae309d241f29cf4e70f62c82c0448744aaf7a6de7'
            '4eeebb258427892348ff336ee6e9c3d737ae547b10de2a5fc32ba8bb83012f7c'
            '1b14901905ca97bde0f3ffd36286c9f3ec51a9f7064948a47523efee274fcdc9'
            '36821ff61e386cdf00f9263391e4bd1437bd4206df76fef7ff68751b32f0f954'
            '832e1166828cce408986557b9e30abee7fea5e6d08eeb1e18aa3c42519b868e1'
            '1f975a397a7d37c330dd3e44e5f7e41169a08234726ab95e1b5a7d4186daf6c7'
            '2cd335a597123adb6070824a46ef9665b4f8b272546cd10c2d4f7a95668fd6f4'
            'f280ad27c797869e8a4a91b9dfdaf00fd556b9ef8fcacee69b202e46094bf340'
            'b6674051251193b2a7b63093494ecefee21ca97b87c16f6d8f51d3a329dd4cf8'
            '8198acddfd84ab36bb9e4f21c6f39e99afa084816dcf3300d85dff5e498fe485'
            '4e6b6f1c49e38dfad7a248a9a0e456f4bfb84752837bc0dcd79c7e88ae2aaa7c'
            'b14b7a19287d12877cb46cc70a715fd25aae7ba475d3d1120392e7adadd23649'
            '5bf7b6559105ee92603dd3db7d48bbf9e442f61667fefbe247d7924564f56bed'
            'c919b6d27e278fedebaf2028e9a199b191734dc8ceb650bec02519bffe086309'
            '8b187aaaf67343c4f74e018c64cc4a4493f669be1b12df4305bcac8f3c0e74a7'
            'd44b3298fec90f813ae88bf7ea92b0985f691bb21c1ab7ca6c6c8f2863658a04')
if [[ -z ${OMARCHY_SRC:-} ]]; then
  source+=("omarchy-${_commit}.tar.gz::https://github.com/omacom/omarchy/archive/${_commit}.tar.gz")
  sha256sums+=('7fc7a8e998b1434a94e47686062b3e0825629f36247dde99ca2235fa37ebfcb2')
fi

prepare() {
  if [[ -n ${OMARCHY_SRC:-} ]]; then
    rm -rf "omarchy-${_commit}"
    mkdir -p "omarchy-${_commit}"
    cp -a "${OMARCHY_SRC}/." "omarchy-${_commit}/"
  fi

  # Whelk's own mark instead of Omarchy's logo, which is their trademark.
  python -I brand.py whelk.svg "omarchy-${_commit}"
  # Then keep the shell away from the parts of the system it does not own.
  python -I adapt.py "omarchy-${_commit}"
  cp logo.txt icon.txt "omarchy-${_commit}/"
  sed 's/currentColor/#8fb8c9/' whelk.svg | rsvg-convert -w 300 -h 300 -o "omarchy-${_commit}/icon.png"
  rm -f "omarchy-${_commit}/default/plymouth/logo.png"

  local file theme="omarchy-${_commit}/themes/osaka-jade"
  mkdir -p "$theme"
  for file in colors.toml icons.theme neovim.lua vscode.json preview.png; do
    cp "osaka-jade--$file" "$theme/$file"
  done
}

package() {
  cd "omarchy-${_commit}"

  # Runtime binaries from bin/, mirrored into /usr/share/omarchy/bin like upstream.
  install -d "$pkgdir/usr/bin" "$pkgdir/usr/share/omarchy/bin"
  local bin base
  for bin in bin/*; do
    [[ -f $bin ]] || continue
    base=${bin##*/}
    install -Dm755 "$bin" "$pkgdir/usr/bin/$base"
    ln -s "/usr/bin/$base" "$pkgdir/usr/share/omarchy/bin/$base"
  done

  install -d "$pkgdir/usr/share/omarchy"
  cp -a shell themes icons config default install "$pkgdir/usr/share/omarchy/"
  install -Dm644 version logo.txt icon.txt icon.png -t "$pkgdir/usr/share/omarchy/"

  # The Omarchy icon font the shell and theme tooling expect at this path
  # (upstream omarchy-settings installs it there).
  install -Dm644 default/fonts/omarchy/omarchy.ttf "$pkgdir/usr/share/fonts/omarchy/omarchy.ttf"

  # Upstream puts this and its uwsm environment where every desktop reads them.
  # Whelk's session adds this directory itself; see env.
  install -Dm644 default/xdg-terminal-exec/hyprland-xdg-terminals.list \
    "$pkgdir/usr/share/omarchy/session-data/xdg-terminal-exec/hyprland-xdg-terminals.list"
  install -Dm644 session-data/applications/*.desktop -t "$pkgdir/usr/share/omarchy/session-data/applications/"
  install -Dm644 "$srcdir/env" "$pkgdir/usr/lib/whelk/env"
  rm -r "$pkgdir/usr/share/omarchy/default/uwsm"

  # Passive templates for system-wide hooks and polkit actions: upstream
  # installs these into /usr/share/libalpm/hooks and /usr/share/polkit-1/actions.
  # whelk does not ship either, so drop them from the tree.
  rm -rf "$pkgdir/usr/share/omarchy/default/libalpm" \
        "$pkgdir/usr/share/omarchy/default/polkit"

  # Upstream's Hyprland autostart also runs first-run provisioning, session
  # wiring, power-profile init and device hooks that assume a full Omarchy
  # install. Replace it with just the shell launch.
  cat >"$pkgdir/usr/share/omarchy/default/hypr/autostart.lua" <<'LUA'
-- whelk: start the shell and nothing else. Upstream Omarchy's version
-- also runs first-run provisioning and session/systemd wiring for a full OS.
hl.on("hyprland.start", function()
  hl.exec_cmd("whelk-session")
end)
LUA

  install -Dm755 "$srcdir/whelk" "$srcdir/whelk-session" -t "$pkgdir/usr/bin/"
  sed -i 's/^complete -o default -F _omarchy_complete omarchy$/& whelk/' "$pkgdir/usr/share/omarchy/default/bash/completions"
  grep -q '_omarchy_complete omarchy whelk$' "$pkgdir/usr/share/omarchy/default/bash/completions"
  # Standard Arch tools in place of commands that need a full Omarchy install.
  local command
  for command in update update-firmware dns doctor launch-files launch-files-cwd; do
    install -Dm755 "$srcdir/omarchy-$command" "$pkgdir/usr/bin/omarchy-$command"
  done
  while read -r command; do
    [[ $command == [a-z]* ]] || continue
    [[ -f $pkgdir/usr/bin/omarchy-$command ]] || { echo "blocked.txt: no omarchy-$command" >&2; return 1; }
    install -m755 "$srcdir/unavailable" "$pkgdir/usr/bin/omarchy-$command"
  done < "$srcdir/blocked.txt"

  install -Dm755 "$srcdir/keep-settings" "$srcdir/lock-before-suspend" "$srcdir/locked-elsewhere" -t "$pkgdir/usr/lib/whelk/"
  install -Dm644 "$srcdir/fonts.conf" "$pkgdir/usr/share/omarchy/default/fonts/whelk-fonts.conf"

  # Without this file the lock screen refuses to lock.
  install -Dm644 "$srcdir/omarchy-lock-password.pam" "$pkgdir/etc/pam.d/omarchy-lock-password"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/osaka-jade--LICENSE" "$pkgdir/usr/share/licenses/$pkgname/osaka-jade-LICENSE"

  # Whelk must not change other desktops: allow only files that are its own.
  local file
  while read -r file; do
    case $file in
      usr/bin/omarchy | usr/bin/omarchy-* | usr/bin/whelk*) ;;
      usr/share/omarchy/* | usr/lib/whelk/* | usr/share/fonts/omarchy/* | usr/share/licenses/whelk-shell/*) ;;
      etc/pam.d/omarchy-lock-password) ;;
      *) echo "Outside Whelk's own files: $file" >&2; return 1 ;;
    esac
  done < <(cd "$pkgdir" && find . ! -type d -printf '%P\n')
}

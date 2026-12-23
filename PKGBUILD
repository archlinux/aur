# Maintainer: Miranda Collins <miranda@stellarx11.org>
pkgbase=stellar-desktop-git
# The optional OBS plugin package is appended below when it is enabled.
pkgname=('stellar-desktop-git')
pkgver=0.9.0.r0.gd58ba5c
pkgrel=1
pkgdesc="Stellar Desktop Environment"
arch=('x86_64')
url="https://github.com/stellarx11/stellar.git"
# The main desktop is Apache-2.0; the separately linked DDC broker and
# Conflux session helper shipped in this package are GPL-2.0-or-later.
license=('Apache-2.0' 'GPL-2.0-or-later')

_bus_package=systemd-libs
_service_init=systemd
if [[ -f /etc/artix-release ]] || grep -Eq '^ID="?artix"?$' /etc/os-release; then
    _bus_package=libelogind
    _service_init=
    if command -v rc-update >/dev/null; then _service_init=openrc; fi
fi

depends=(
	'glibc'
	'lua'
	'lua-socket'
	'lua-dkjson'
	'lua-lgi'
	# Prebuilt Awesome can still use Lua 5.4 alongside the default Lua.
	'lua54-socket'
	'lua54-dkjson'
	'gdk-pixbuf2'
	'libxcb'
	'xcb-util'
	'xcb-util-cursor'
	'xcb-util-errors'
	'xcb-util-keysyms'
	'libxkbcommon'
	'libxkbcommon-x11'
	'cairo'
	'freetype2'
	'libdrm'
	'libpciaccess'
	'libx11'
	# libEGL + libGLESv2 for Stellar's own screensavers (and Stargazer's GPU
	# path); the GPU driver (mesa, nvidia-utils) supplies the vendor library.
	'libglvnd'
	'libxdamage'
	'libxrandr'
	'xorg-xrandr'
	'xterm'
	'libxcursor'
	'libxi'
	'libxext'
	'libxcomposite'
	'libxnvctrl'
	'libxtst'
	'libxres'
	'libxcvt'
	'polkit'
	'fontconfig'
	'xsettingsd'
	'xorg-server'
	'xorg-fonttosfnt'
	# Default font roles: UI "Libertinus Sans" (LibertinusSans-*.otf) and
	# monospace "Luxi Mono" (TrueType; a Type 1 copy is not usable by
	# Pango/WebKit). "Open Sans" and "Liberation Serif" are used by the
	# Stargazer web browser. Misc Fixed supplies the bitmap Autofont.
	'otf-libertinus'
	'ttf-luxi'
	'ttf-opensans'
	'ttf-liberation'
	'xorg-fonts-misc'
	'xorg-xrdb'
	'xorg-setxkbmap'
	'xorg-xkbcomp'
	'glib2'
	'dbus'
	"${_bus_package}"
	'pam'
	'libical'
	'libnm'
	'libpulse'
	'libpipewire'
	'poppler-glib'
	'mpv'
	'ffmpeg'
	'wpewebkit'
	'gst-plugins-good'
	'xdg-desktop-portal'
	'xdg-utils'
	'awesome-git'
	'picom'
	'ddcutil>=2.2.6'
	'util-linux-libs'
	'curl'
)

optdepends=(
    'wezterm: first choice for automatic Conflux terminals'
    'alacritty: fully supported Conflux terminal emulator'
    'networkmanager: network management service for the Network settings page'
    'libcups: Printers settings page'
    'cups: printing service for the Printers settings page'
    'pipewire-pulse: PulseAudio-compatible audio service (alternative: pulseaudio)'
    'pulseaudio: alternative audio service to pipewire-pulse'
    'udisks2: removable-drive mounting in Meridian and the file chooser'
    'upower: battery state, low-battery warnings and lid detection on laptops'
    'power-profiles-daemon: power profile selection in the battery applet'
    'gvfs: virtual filesystem mounts in Meridian and the file chooser'
    'librsvg: SVG application icons in the Open With chooser'
    'fcitx5: input method support when enabled in Settings'
    'xf86-video-amdgpu: preferred AMDGPU Xorg DDX; Stellar falls back to modesetting without it'
    'xf86-video-ati: preferred Radeon Xorg DDX; Stellar falls back to modesetting without it'
    'xscreensaver-hacks: the classic xscreensaver hacks as additional screensavers'
    'xscreensaver: alternative source of the xscreensaver hacks'
    'switchres: CRT modeline generation and video mode switching'
    'dosfstools: FAT and Atari GEMDOS filesystems in Sark'
    'btrfs-progs: Btrfs filesystems in Sark'
    'xfsprogs: XFS filesystems in Sark'
    'f2fs-tools: F2FS filesystems in Sark'
    'exfatprogs: exFAT filesystems in Sark'
    'ntfs-3g: NTFS filesystems in Sark'
    'cryptsetup: encrypted (LUKS2) partitions in Sark'
    'lvm2: LVM physical volumes in Sark'
)
# vulkan-headers: builds Stellar's NVIDIA present-mode Vulkan layer.
# python: embeds Stargazer's JavaScript at build time (make's pre-build
# dependency check requires it).
makedepends=('git' 'gcc' 'make' 'pkgconf' 'python' 'vulkan-headers')

# Optional Qt plugins, bundled in this same package when built.
# Defaults: build each plugin only if its qmake is already installed.
# Override with STELLAR_QT5=on|off|auto and STELLAR_QT6=on|off|auto.
# "on" adds the corresponding build dependency so makepkg -s can install it;
# "off" skips that plugin even on a machine with Qt installed.
# Qt is never a required runtime dependency of the desktop package.
# Rebuild bundled plugins after Qt upgrades: they use Qt's private QPA API.
_qt5=${STELLAR_QT5:-auto}
_qt6=${STELLAR_QT6:-auto}

_qt_enabled() {
    case "$1" in
        auto) if command -v "$2" >/dev/null 2>&1; then printf 1; fi ;;
        on) printf 1 ;;
        off) ;;
        *) printf 'Invalid Qt plugin setting: %s (use auto, on, or off)\n' "$1" >&2
           return 1 ;;
    esac
}
_with_qt5=$(_qt_enabled "$_qt5" qmake-qt5) || return 1
_with_qt6=$(_qt_enabled "$_qt6" qmake6) || return 1
if [[ -n $_with_qt5 ]]; then
    makedepends+=('qt5-base')
    optdepends+=('qt5-base: load the bundled Qt 5 appearance plugin and style probe')
fi
if [[ -n $_with_qt6 ]]; then
    makedepends+=('qt6-base')
    optdepends+=('qt6-base: load the bundled Qt 6 appearance plugin and style probe')
fi

# Optional Fcitx module, in this same package. "on" supplies the build SDK;
# "auto" bundles it only when the complete SDK is already installed.
# Fcitx remains an optional runtime dependency in every case.
_fcitx5=${STELLAR_FCITX5:-auto}
_with_fcitx5=
case "$_fcitx5" in
    auto) if command -v cmake >/dev/null 2>&1 &&
             pkg-config --atleast-version=5.1.21 Fcitx5Core 2>/dev/null &&
             pacman -Qq extra-cmake-modules >/dev/null 2>&1; then
              _with_fcitx5=1
          fi ;;
    on) _with_fcitx5=1 ;;
    off) ;;
    *) printf 'Invalid STELLAR_FCITX5 setting: %s (use auto, on, or off)\n' "$_fcitx5" >&2
       return 1 ;;
esac
if [[ -n $_with_fcitx5 ]]; then
    makedepends+=('cmake' 'extra-cmake-modules' 'fcitx5>=5.1.21')
    license+=('LGPL-2.1-or-later')
fi

# Optional OBS Studio source plugin (stellar-display-capture), packaged
# SEPARATELY as obs-stellar-display-capture-git so that installing Stellar
# never pulls in OBS. Same knob as above: STELLAR_OBS=auto|on|off. "on" adds
# the build dependencies so makepkg -s can install them; "auto" builds the
# plugin package only when CMake, libobs and the XCB components are already
# installed. Rebuild the plugin package after OBS major upgrades.
# For the AUR's .SRCINFO, generate with STELLAR_OBS=on so helpers see both
# packages and the OBS build dependencies.
_obs=${STELLAR_OBS:-auto}
_with_obs=
case "$_obs" in
    auto) if command -v cmake >/dev/null 2>&1 &&
             pkg-config --exists libobs xcb xcb-shm xcb-randr xcb-render \
                 xcb-composite xcb-xfixes 2>/dev/null; then
              _with_obs=1
          fi ;;
    on) _with_obs=1 ;;
    off) ;;
    *) printf 'Invalid STELLAR_OBS setting: %s (use auto, on, or off)\n' "$_obs" >&2
       return 1 ;;
esac
if [[ -n $_with_obs ]]; then
    pkgname+=('obs-stellar-display-capture-git')
    # libobsConfig.cmake requires SIMDe headers during configuration.
    makedepends+=('cmake' 'obs-studio' 'simde')
fi

# Use the existing Makefile's per-major detection overrides. No Makefile
# patch is required; the Qt and Fcitx plugins are bundled in the desktop
# package and only the OBS plugin is split out. Select real browser/player
# backends so missing libraries cannot silently produce placeholder apps,
# and require the first-class screensavers rather than silently skipping them.
_make_args=(
    PREFIX=/usr
    "HAVE_QT5=$_with_qt5"
    "HAVE_QT6=$_with_qt6"
    "FCITX5=$(if [[ -n $_with_fcitx5 ]]; then printf on; else printf off; fi)"
    "OBS=$(if [[ -n $_with_obs ]]; then printf on; else printf off; fi)"
    OBS_BUILD_TYPE=None
    STARGAZER_ENGINE=wpe2
    PHOSPHOR_BACKEND=mpv
    ARECIBO_BACKEND=mpv
    SAVERS=on
    VK_PRESENT=on
)

source=("git+https://github.com/stellarx11/stellar.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/stellar"
    local description
    description=$(git describe --tags --long --match 'v[0-9]*.[0-9]*.[0-9]*' --exclude '*-*' HEAD 2>/dev/null) || {
        # A local checkout may predate the first release tag.
        printf 'r%s.%s\n' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
        return
    }
    [[ $description =~ ^v([0-9]+\.[0-9]+\.[0-9]+)-([0-9]+)-(g[0-9a-f]+)$ ]] || return 1
    printf '%s.r%s.%s\n' "${BASH_REMATCH[1]}" "${BASH_REMATCH[2]}" "${BASH_REMATCH[3]}"
}

# Keep makepkg metadata queries quiet. Warn before compilation and again
# after staging the desktop package, including makepkg --repackage.
_stellar_qt_notice() {
    local major=6 color='' reset=''
    if [[ -n $_with_qt6 ]]; then
        return 0
    elif [[ $_qt6 == off ]]; then
        [[ $_qt5 == auto && -z $_with_qt5 ]] || return 0
        major=5
    fi
    if [[ -t 2 && ${TERM:-dumb} != dumb && -z ${NO_COLOR:-} &&
          ${COLOR:-1} != 0 && " ${BUILDENV[*]-} " != *" !color "* ]]; then
        color=$'\033[1;38;5;208m'
        reset=$'\033[0m'
    fi
    {
        printf '\n%s==> WARNING: Stellar will ship without Qt %s integration.%s\n' "$color" "$major" "$reset"
        printf '    Qt is optional. Stellar itself will work without it.\n'
        printf '    Installing Qt %s later will not add the Stellar theme plugin or style probe.\n' "$major"
        printf '    To include them, rebuild from the PKGBUILD with:\n'
        printf '        STELLAR_QT%s=on makepkg -sfi\n' "$major"
        printf '    This adds qt%s-base as a build dependency only.\n' "$major"
        if [[ $major == 6 && $_qt5 == auto && -z $_with_qt5 ]]; then
            printf '    For both versions: STELLAR_QT5=on STELLAR_QT6=on makepkg -sfi\n'
        fi
        printf '\n'
    } >&2
}

build() {
    _stellar_qt_notice
    cd "$srcdir/stellar"
    # Always rebuild the selected plugins against the current private Qt API,
    # and remove stale plugins from a prior build with different Qt settings.
    rm -rf build/qt5 build/qt6 build/fcitx5 build/obs
    make "${_make_args[@]}"
}

package_stellar-desktop-git() {
    provides=('stellar-desktop')
    conflicts=('stellar-desktop')
    # The screen lock's PAM service. An administrator may point it at a
    # different stack; an upgrade must not undo that.
    backup=('etc/pam.d/stellar-lock')
    cd "$srcdir/stellar"
    # Also protect makepkg --repackage: the original install rule copies any
    # plugin binary it finds, even if that Qt major is disabled for this run.
    if [[ -z $_with_qt5 ]]; then rm -rf build/qt5; fi
    if [[ -z $_with_qt6 ]]; then rm -rf build/qt6; fi
    if [[ -z $_with_fcitx5 ]]; then
        rm -rf build/fcitx5
    elif [[ ! -f build/fcitx5/stellarim.so || ! -f build/fcitx5/stellarim-enabled ]]; then
        printf 'Fcitx 5 addon has not been built; rebuild without --repackage.\n' >&2
        return 1
    fi
    # Enabling a plugin requires an actual build, not just a metadata change.
    local major enabled
    for major in 5 6; do
        enabled="_with_qt$major"
        if [[ -n ${!enabled} && ( ! -f build/qt$major/platformthemes/libstellarplatformtheme.so
                                  || ! -f build/qt$major/styleprobe/stellar-qt$major-styles ) ]]; then
            printf 'Qt %s plugin has not been built; rebuild without --repackage.\n' "$major" >&2
            return 1
        fi
    done
    # OBS=off (the last assignment wins): the OBS plugin belongs to its own
    # package below, never to the desktop package.
    make "${_make_args[@]}" OBS=off DESTDIR="$pkgdir" install
    if [[ -n $_service_init ]]; then
        make "${_make_args[@]}" DESTDIR="$pkgdir" "install-service-$_service_init"
    fi

    install -Dm644 tools/ddc/COPYING "$pkgdir/usr/share/licenses/$pkgname/ddcd-COPYING"
    install -Dm644 tools/conflux/COPYING "$pkgdir/usr/share/licenses/$pkgname/conflux-session-COPYING"
    install -Dm644 tools/conflux/PROVENANCE.md "$pkgdir/usr/share/licenses/$pkgname/conflux-PROVENANCE.md"
    if [[ -n $_with_fcitx5 ]]; then
        install -Dm644 fcitx5/COPYING "$pkgdir/usr/share/licenses/$pkgname/stellarim-COPYING"
    fi
    _stellar_qt_notice
}

package_obs-stellar-display-capture-git() {
    pkgdesc="Stellar Display Capture: OBS Studio X11 screen/window source for Stellar and ZaphodHeads setups"
    license=('GPL-2.0-or-later')
    depends=('obs-studio' 'libxcb' 'glibc')
    optdepends=()
    provides=('obs-stellar-display-capture')
    conflicts=('obs-stellar-display-capture')

    cd "$srcdir/stellar"
    if [[ ! -f build/obs/stellar-display-capture-enabled ]]; then
        printf 'OBS plugin has not been built; rebuild without --repackage.\n' >&2
        return 1
    fi
    make "${_make_args[@]}" DESTDIR="$pkgdir" install-obs
    install -Dm644 obs/stellar-display-capture/COPYING "$pkgdir/usr/share/licenses/$pkgname/COPYING"
}

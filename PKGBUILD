# Maintainer: Hazmi Alfarizqi <contact@hzmi.xyz>
#
# Tern is Stencil's multiplexing terminal, MIT-licensed, with its source at
# <https://github.com/stencil-hq/tern>. This package installs the prebuilt
# Linux archive from Stencil's build service, the same file Tern's own
# installer and updater use.
#
# To bump the package: ./update.sh [VERSION]. It reads version, build id and
# SHA-256 from <https://build.stencil.so/api/products/tern/builds> and
# regenerates .SRCINFO; the build id's last seven characters are the commit
# `tern --version` prints.
#
# Notes
# * The binary draws through wgpu, which dlopens Vulkan, EGL and the Wayland
#   client, so those loaders are runtime dependencies even though nothing links
#   them.
# * It carries its fonts inside the ELF in a section without section headers:
#   stripping rewrites the file from those headers and drops them, hence
#   !strip.
# * It can update itself (Check for updates / Restart to update in the command
#   palette) and that cannot replace a pacman-owned /usr/bin/tern. The in-app
#   auto-update setting is `auto_update` in ~/.config/tern/settings.json.

pkgname=stencil-tern-bin
pkgver=1.0.2
pkgrel=1
_build=20261222-113618-2d7f515
pkgdesc="Native terminal workspace whose sessions outlive the window"
arch=('x86_64')
url="https://github.com/stencil-hq/tern"
license=('MIT')
depends=(
  'bubblewrap'                # sandboxes the WebKit web processes
  'desktop-file-utils'        # `tern register` refreshes the desktop and MIME caches
  'gcc-libs'                  # libstdc++, libgcc_s
  'glib-networking'           # WebKit's TLS backend
  'glibc'
  'gsettings-desktop-schemas' # without the schemas GTK reports -1 DPI on Wayland
  'gtk-update-icon-cache'     # refreshes the icon cache we install into
  'hicolor-icon-theme'
  'libglvnd'                  # dlopened: EGL and GLES for wgpu
  'libxkbcommon'              # dlopened: keyboard handling under Wayland
  'libxkbcommon-x11'          # dlopened: keyboard handling under X11 and XWayland
  'pam'                       # dlopened
  'pipewire'                  # dlopened
  'shared-mime-info'
  'vulkan-icd-loader'         # dlopened: the renderer
  'wayland'                   # dlopened: libwayland-client, libwayland-egl
  'webkit2gtk-4.1'            # dlopened: browser panes (or wpewebkit + wpebackend-fdo)
  'xdg-utils'                 # xdg-open for sign-in and links, xdg-mime for register
)
optdepends=(
  'git: install plugins from GitHub, and the git pane'
  'libsecret: keep the sign-in in the keyring (secret-tool)'
  'libnotify: desktop notifications (notify-send)'
  'zenity: native file dialogs (kdialog does the same)'
  'openssh: remote hosts and ssh keys'
  'perf: profiling from perf script output'
)
conflicts=('tern') # jackc/tern also installs /usr/bin/tern
options=('!strip' '!debug')
source=("Tern-$pkgver-linux-x86_64.tar.gz::https://build.stencil.so/d/tern/$_build/Tern-$pkgver-linux-x86_64.tar.gz")
sha256sums=('3465df72e0d017aca41259e2958fde7649415c6b387c90d79b51dfbf92b405ba')

package() {
	install -Dm755 "$srcdir/tern/tern" "$pkgdir/usr/bin/tern"
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
		"$srcdir/tern/LICENSE" "$srcdir/tern/THIRD-PARTY-NOTICES.txt"

	# `tern register` writes its launcher entries and its embedded icons into the
	# XDG data directory of $HOME, as it does for the portable tarball; run it
	# against a throwaway home and install what it wrote.
	local _home="$srcdir/register-home"
	install -d "$_home"
	env -u XDG_DATA_HOME -u XDG_CONFIG_HOME -u XDG_STATE_HOME \
		HOME="$_home" "$pkgdir/usr/bin/tern" register

	install -d "$pkgdir/usr/share"
	cp -a "$_home/.local/share/applications" "$_home/.local/share/icons" "$pkgdir/usr/share/"
	# These are caches the pacman hooks regenerate from what is on disk (or, for
	# intent.cache, an empty one register leaves); the copies hold only Tern's
	# own entries.
	rm -f "$pkgdir/usr/share/icons/hicolor/icon-theme.cache" \
		"$pkgdir/usr/share/applications/mimeinfo.cache" \
		"$pkgdir/usr/share/applications/intent.cache"

	local _entry _main="$pkgdir/usr/share/applications/so.stencil.tern.desktop"
	local _entries=("$pkgdir"/usr/share/applications/so.stencil.tern*.desktop)

	# register records the path it was run from. Rewrite the path only, so the
	# arguments, field codes (--open-file %f, --open-url %u) and the rest of each
	# entry survive.
	for _entry in "${_entries[@]}"; do
		sed -i -E \
			-e "s|^TryExec=.*|TryExec=/usr/bin/tern|" \
			-e 's|^Exec="[^"]*"|Exec=/usr/bin/tern|' \
			-e 's|^Exec=[^ "][^ ]*|Exec=/usr/bin/tern|' \
			"$_entry"
		# The file and URL handlers are NoDisplay and must not claim windows of
		# their own, or they compete with the launcher for taskbar grouping.
		[[ $_entry == "$_main" ]] || sed -i -e '/^StartupWMClass=/d' "$_entry"
	done

	for _entry in "${_entries[@]}"; do
		if ! grep -q -e '^Exec=/usr/bin/tern' "$_entry"; then
			echo "error: ${_entry##*/} does not start /usr/bin/tern" >&2
			return 1
		fi
		if grep -q -e "$pkgdir" -e "$srcdir" "$_entry"; then
			echo "error: ${_entry##*/} still points into the build directory" >&2
			return 1
		fi
	done
}

# Maintainer: Sato Ki <satoki at em dot advant dot click>
# Co-Maintainer: C.Schmidpeter <>

# On first launch the app bootstraps a per-user Python environment under
# ~/.unsloth/studio (PyTorch, llama.cpp, ...) by running the install.sh it ships
# in /usr/lib/Unsloth. Nothing is written outside $HOME and no root is needed;
# the script's apt/sudo paths are gated behind `command -v apt-get` and are dead
# on Arch. It does hard-require a download transport, hence curl in depends.
# Within $HOME it also symlinks ~/.local/bin/unsloth to the venv's CLI and
# prepends ~/.local/bin to PATH in ~/.zshrc, ~/.profile, ~/.bashrc,
# ~/.bash_profile and ~/.config/fish/conf.d/unsloth.fish (each marked
# "# Added by Unsloth installer"); package removal does not undo these.

pkgname=unsloth-desktop-bin
pkgver=0.1.932.beta
pkgrel=1
pkgdesc='Unsloth - train and run open models locally (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://unsloth.ai/'
license=('AGPL-3.0-only')
# Mostly the binary's DT_NEEDED entries. libayatana-appindicator is the exception:
# nothing links against it, but tauri 2.11's TrayIconBuilder runs unconditionally in
# app setup and libappindicator-sys 0.9 dlopens the library there, panicking in main
# before any window if it is missing -- so the deb's libappindicator3-1 was right and
# a DT_NEEDED-only reading of the binary is not. It probes ayatana first, falling back
# to libappindicator; the ayatana package satisfies the first probe, so it alone is
# enough. The other dlopened sonames need no entry: libX11/libXi (x11-dl), libGLESv2
# and libgcc_s all arrive transitively via gtk3/webkit2gtk, and libunity is an Ubuntu
# taskbar-badge nicety that is absent from Arch entirely and soft-fails.
depends=(
	'cairo'
	'curl'
	'dbus'
	'gdk-pixbuf2'
	'glib2'
	'gtk3'
	'libayatana-appindicator'
	'libsoup3'
	'webkit2gtk-4.1'
)
optdepends=(
	'git: fetches the triton_kernels training speedup during setup'
	'cmake: build llama.cpp from source instead of using the prebuilt'
	'gcc: build llama.cpp from source instead of using the prebuilt'
	'rocminfo: AMD GPU gfx arch detection; without it setup guesses from PCI IDs'
	'amdsmi: AMD GPU gfx arch detection; without it setup guesses from PCI IDs'
)
provides=("unsloth")
conflicts=("unsloth")
options=('!strip')

_tag="v${pkgver/.beta/-beta}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb"::"https://github.com/unslothai/unsloth/releases/download/${_tag}/Unsloth-Desktop-Ubuntu.deb")
sha256sums_x86_64=('2dcdc82646844c222c6d76fa4a1278b827d588fd292140fe45adab09d1b39935')
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb"::"https://github.com/unslothai/unsloth/releases/download/${_tag}/Unsloth-Desktop-Ubuntu-ARM64.deb")
sha256sums_aarch64=('ae303213860514acf117fe6c3a7c98b569631023231761d93c227eafa4f7c294')

package() {
	bsdtar -xf data.tar.gz -C "$pkgdir"

	local _apps="$pkgdir/usr/share/applications"

	# The toplevel sets app_id "unsloth-studio" (verified with WAYLAND_DEBUG=1),
	# but upstream names the entry Unsloth.desktop. KWin resolves a Wayland
	# window's icon by looking up "<app_id>.desktop" and falls back to the
	# generic Wayland logo when that misses -- which is why Overview/alt-tab
	# showed no icon while the Task Manager, which also matches on
	# StartupWMClass, showed the right one. Renaming makes the lookup succeed.
	# Nothing refers to the old basename: the entry keeps its own unsloth://
	# MimeType, and on first launch the app also writes
	# ~/.local/share/applications/unsloth-studio-handler.desktop for the same
	# scheme, which takes precedence as the per-user entry. Both run
	# /usr/bin/unsloth-studio.
	mv "$_apps/Unsloth.desktop" "$_apps/unsloth-studio.desktop"

	# Upstream ships an empty Categories= line, which desktop-file-validate
	# rejects and some menu implementations choke on.
	sed -i 's/^Categories=$/Categories=Development;Science;/' \
		"$_apps/unsloth-studio.desktop"

	# This polkit action lets the app pkexec itself as root with
	# --install-debian-update, its in-app updater for the .deb (dpkg-query +
	# apt-get). Updates on Arch go through pacman, so the action has no use here
	# and only adds a root entry point outside the package manager.
	rm -r "$pkgdir/usr/share/polkit-1"
}

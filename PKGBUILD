# Maintainer: hiruocha <hiruocha[at]outlook[dot]com>
# Contributor: Richardn <rniu5 at jh dot edu>
# Contributor: HurricanePootis <hurricanepootis@protonmail.com>
# Contributor: Łukasz Mariański <lmarianski at protonmail dot com>

_electron=electron42
# Important: Remember to check https://github.com/microsoft/vscode/wiki/How-to-Contribute#prerequisites for target node version

pkgname=codium
pkgver=1.143.17232
pkgrel=1
pkgdesc="VS Code without MS branding/telemetry/licensing. - System-wide Electron edition"
arch=('x86_64' 'aarch64' 'armv7h')
url="https://github.com/VSCodium/vscodium"
license=('MIT')
options=(!strip !debug)
depends=("$_electron" 'libsecret' 'libx11' 'libxkbfile' 'ripgrep' 'nodejs' 'python-fonttools' 'python' 'perl' 'webkit2gtk-4.1' 'util-linux-libs' 'glibc' 'dbus' 'gtk3' 'curl' 'libsoup3' 'openssl' 'glib2' 'libgcc' 'libstdc++' 'bash')
optdepends=(
	'gvfs: For move to trash functionality'
	'libdbusmenu-glib: For KDE global menu'
)
makedepends=('git' 'python' 'nodejs-lts-krypton' 'node-gyp' 'npm' 'jq' 'cargo')
provides=(
	'vscodium'
)
conflicts=(
	'vscodium'
)
source=(
	"${pkgname}::git+https://github.com/VSCodium/vscodium.git#tag=${pkgver}"
	"codium-electron.patch"
	"${pkgname}.sh"
	"${pkgname}.js"
	"${pkgname}.desktop"
	"${pkgname}-uri-handler.desktop"
)
sha256sums=('5f6a3946857c2d851e85ae43baf70f771cf292211e0d4ab230b82c211ef73564'
            'fafa705e51ed4d3044ab8fa2d7970efec8d0046883ebef1b86ebcef3394fa22d'
            '570f54492b900eada14c0686cfe5c2791a4468990147da202cc6423816a52193'
            '9b1f31a2c5d5e7c4f9e564a14d9ae8dfed02ea272cf78eb2fab60986100ff4b1'
            '4858ebf0ceb675ceebb6e4725dc8e6b8e992ee693d30eccf3e46077f08ab002f'
            '98f00264d4ae6ddcc2c49c4b796e1c00afa1ed6c3f7fb290c1effd800facd977')

# Even though we don't officially support other archs, let's
# allow the user to use this PKGBUILD to compile the package
# for his architecture
case "$CARCH" in
  i686)
    _vscode_arch=ia32
    ;;
  x86_64)
    _vscode_arch=x64
    ;;
  armv7h)
    _vscode_arch=arm
    ;;
  *)
    # Needed for mksrcinfo
    _vscode_arch=DUMMY
    ;;
esac

shopt -s extglob

prepare() {
	# Abort early if the user does not have the selected electron version installed
	if ! which $_electron; then
		echo "Selected electron missing from system. Modify PKGBUILD and retry."
		exit 1
	fi

	# Point to system electron in launcher scripts
	# Do not use inplace sed so that user could change electron version in rebuilds
	sed -i "s/@ELECTRON@/${_electron}/" "$srcdir/${pkgname}.sh"
	sed -i "s/@ELECTRON@/${_electron}/" "$srcdir/${pkgname}.js"

	cd "$srcdir/codium"

	# Remove old build
	if [ -d vscode ]; then
		rm -rf vscode VSCode*
	fi

	# Mangle original vscodium build script to build against system electron
	patch -u build.sh -i $srcdir/codium-electron.patch

	sed -i '/^[[:space:]]*rustup/d' build_cli.sh
}

build() {
	export SHOULD_BUILD="yes"
	export SHOULD_BUILD_REH="no"
	export CI_BUILD="no"
	export OS_NAME="linux"
	export VSCODE_ARCH="${_vscode_arch}"
	export VSCODE_QUALITY="stable"
	export RELEASE_VERSION="${pkgver}"
	export DISABLE_UPDATE="yes"
	export HOME="${srcdir}"

	cd "$srcdir/codium"

	# the app will be updated with pacman
	export DISABLE_UPDATE="yes"

	# https://github.com/nodejs/node/issues/51555
	export DISABLE_V8_COMPILE_CACHE=1

	export CARGO_TARGET_DIR=${srcdir}/${pkgname}/vscode/cli/target

	. dev/build.sh
}

package() {
	# Reference: https://aur.archlinux.org/packages/vscodium
	install -d -m755 ${pkgdir}/usr/bin
	install -d -m755 ${pkgdir}/usr/share/{applications,pixmaps}
	install -d -m755 ${pkgdir}/usr/share/licenses/${pkgname}

	# vscodium-electron modification: put resource files and vscodium.js under /usr/lib/
	install -dm755 "${pkgdir}/usr/lib/${pkgname}"

	# vscodium-electron modification: Only install licenses, files and shell completions under resources/
	install -Dm644 "${srcdir}/${pkgname}/VSCode-linux-${_vscode_arch}/resources/app/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 "${srcdir}/${pkgname}/VSCode-linux-${_vscode_arch}/resources/app/ThirdPartyNotices.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	cp -r --no-preserve=ownership --preserve=mode "${srcdir}/${pkgname}"/VSCode-linux-${_vscode_arch}/resources/app/!(LICENSE.txt|ThirdPartyNotices.txt) "$pkgdir/usr/lib/${pkgname}/"
	cp -r --no-preserve=ownership --preserve=mode "${srcdir}/${pkgname}"/VSCode-linux-${_vscode_arch}/resources/completions "$pkgdir/usr/lib/${pkgname}/"

	# vscodium-electron modification: Use custom launcher scripts
	install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm755 "${srcdir}/${pkgname}.js" "${pkgdir}/usr/lib/${pkgname}/${pkgname}.js"

	# vscodium-electron modification: We handle Wayland at vscodium.sh level
	install -D -m644 ${pkgname}.desktop ${pkgdir}/usr/share/applications/${pkgname}.desktop
	install -D -m644 ${pkgname}-uri-handler.desktop ${pkgdir}/usr/share/applications/${pkgname}-uri-handler.desktop
	install -D -m644 "${srcdir}/${pkgname}/VSCode-linux-${_vscode_arch}/resources/app/resources/linux/code.png" ${pkgdir}/usr/share/pixmaps/${pkgname}.png

	# Symlink shell completions
	install -d -m755 ${pkgdir}/usr/share/zsh/site-functions
	install -d -m755 ${pkgdir}/usr/share/bash-completion/completions
	# vscodium-electrion modification: Shell completion files changed locations
	ln -s /usr/lib/${pkgname}/completions/zsh/_codium ${pkgdir}/usr/share/zsh/site-functions
	ln -s /usr/lib/${pkgname}/completions/bash/codium ${pkgdir}/usr/share/bash-completion/completions

	# vscodium-electron modification: Replace bundled ripgrep with system ripgrep
	ln -sf /usr/bin/rg ${pkgdir}/usr/lib/${pkgname}/node_modules.asar.unpacked/@vscode/ripgrep-universal/bin/linux-${_vscode_arch}/rg

	# Install license
	install -Dm644 "$srcdir/${pkgname}/LICENSE" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"

	# Clean up sourcemaps
	cd "$pkgdir/usr/lib/${pkgname}"
	find . -type f -name *.map -exec rm {} \;
}

# Maintainer: Dominic Giebert <dominic.giebert@gmail.com>
# Contributor: Parker Johansen <johansen.parker@gmail.com>

pkgname=rancher-desktop
pkgdesc='Rancher Desktop is an open-source project to bring Kubernetes and container management to the desktop'
pkgver=1.25.0
pkgrel=1
arch=('x86_64' 'aarch64')
license=('Apache')
url='https://rancherdesktop.io/'
makedepends=('nvm' 'nodejs' 'imagemagick' 'go')
provides=('rancher-desktop' 'docker' 'helm' 'kubectl' 'nerdctl' 'limactl')
depends=('qemu')
source=("https://github.com/rancher-sandbox/rancher-desktop/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('22d8e799e29ed3bb32512e2bb4e03789cc3c1ea7af4353e202f772fe83d6c432')
options=(!debug)

# https://wiki.archlinux.org/title/Node.js_package_guidelines#Using_nvm
_ensure_local_nvm() {
	which nvm >/dev/null 2>&1 && nvm deactivate && nvm unload
	export NVM_DIR="${srcdir}/.nvm"
	source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
}

prepare() {
	_ensure_local_nvm
	nvm install 22

	# Install Yarn as it is used in the following steps
	npm install --global yarn
	yarn set version stable

	cd "${pkgname}-${pkgver}"
	sed -i "s|childProcess.execFileSync('git', \['describe', '--tags'\]).toString().trim()|'v${pkgver}'|g" scripts/package.ts
}

build() {
	_ensure_local_nvm

	export GOFLAGS="-trimpath"
	export CFLAGS+=" -ffile-prefix-map=$srcdir=."
	export CXXFLAGS+=" -ffile-prefix-map=$srcdir=."

	cd "${pkgname}-${pkgver}"
	# Generate icons
	icon="resources/icons/logo-square-512.png"
	for size in 512x512 256x256 128x128 96x96 64x64 48x48 32x32 24x24 16x16; do
		mkdir "share/icons/hicolor/${size}/apps" -p
		magick "${icon}" -resize "${size}" "share/icons/hicolor/${size}/apps/${pkgname}.png"
	done

	sed -i "s|target: \[ zip \]|target: [ dir ]|g" packaging/electron-builder.yml

	# Remove Flatpak and appimage as they are not needed
	rm packaging/linux/appimage.yml
	rm packaging/linux/flatpak.yaml
	# https://github.com/rancher-sandbox/rancher-desktop#how-to-run
	yarn
	yarn build
	yarn package --publish=never
}

package() {
	cd "${pkgname%-bin}-$pkgver"

	# Copy over the data
	install -d "$pkgdir/opt/${pkgname}"
	install -d "$pkgdir/usr/share/icons/hicolor/"
	cp -r dist/linux-unpacked/* "$pkgdir/opt/${pkgname}/"
	cp -r share/icons/hicolor/* "$pkgdir/usr/share/icons/hicolor/"
	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"

	# Add integration for desktop env
	install -Dm644 dist/linux-unpacked/resources/resources/linux/rancher-desktop.desktop -t "$pkgdir/usr/share/applications"
	install -Dm644 dist/linux-unpacked/resources/resources/linux/rancher-desktop.appdata.xml -t "$pkgdir/usr/share/metainfo"

	# Fix strip errors
	[[ "$CARCH" == "x86_64" ]] && rm "$pkgdir/opt/rancher-desktop/resources/app.asar.unpacked/node_modules/posix-node/dist/aarch64-linux-gnu.node"
	[[ "$CARCH" == "aarch64" ]] && rm "$pkgdir/opt/rancher-desktop/resources/app.asar.unpacked/node_modules/posix-node/dist/x86_64-linux-gnu.node"
	rm -rf "$pkgdir/opt/rancher-desktop/resources/resources/darwin"

	# Creating the symlink for better usage
	install -d "$pkgdir"/usr/bin/
	ln -sf /opt/${pkgname}/${pkgname} ${pkgdir}/usr/bin/${pkgname}
}

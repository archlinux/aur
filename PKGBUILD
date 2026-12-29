pkgname=mcpelauncher-linux-bin
pkgver=1.8.9.51441808842.1~bookworm
pkgrel=3
pkgdesc="Minecraft Bedrock Launcher for Linux"
arch=('x86_64')
url="https://minecraft-linux.github.io"
license=('GPL-3.0-only' 'MIT')
provides=(mcpelauncher-client)
conflicts=(mcpelauncher-linux mcpelauncher-linux-git)
depends=(glibc libgcc libstdc++ openssl qt6-base qt6-declarative qt6-webengine freeglut zlib)
optdepends=('mcpelauncher-ui: GUI for Launcher')

source=("https://minecraft-linux.github.io/pkg/deb/pool/bookworm/main/m/mcpelauncher-manifest/mcpelauncher-manifest_${pkgver}_amd64.deb")
b2sums=('729d385014f02743470718aaa6ecfbdc69238b4c9cef0963feec50246216e6bd06f3416b2b88fdf21b9ab7daae12fa7434b043bc2721a60297801d94bc0c5498')
noextract=("mcpelauncher-manifest_${pkgver}_amd64.deb")

package() {
    ar vx "${srcdir}/mcpelauncher-manifest_${pkgver}_amd64.deb" data.tar.gz 1>/dev/null
    tar -xzf data.tar.gz -C "${srcdir}"
	mkdir -p "${pkgdir}"/{etc/profile.d,opt/mcpelauncher-bin/{bin,share}}
	cp -r "${srcdir}"/usr/share "${pkgdir}"/opt/mcpelauncher-bin
	install -Dm755 "${srcdir}"/usr/bin/* -t "${pkgdir}"/opt/mcpelauncher-bin/bin/
	echo 'export PATH="$PATH:/opt/mcpelauncher-bin/bin"' > ${pkgdir}/etc/profile.d/mcpelauncher-bin.sh
	chmod 755 ${pkgdir}/etc/profile.d/mcpelauncher-bin.sh
}

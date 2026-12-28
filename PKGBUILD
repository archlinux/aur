# Maintainer: bigshans <wo199710@hotmail.com>

pkgname=beaver-notes-git
pkgver=r2332.92d0059a
pkgrel=1
pkgdesc="Open-source, local-first workspace for notes, projects, and meetings."
arch=('x86_64')
url="https://www.beavernotes.com/"
license=('MIT')
depends=('alsa-lib'
        'cairo'
        'dbus'
        'fontconfig'
        'gdk-pixbuf2'
        'glib2'
        'gtk3'
        'hicolor-icon-theme'
        'libgcc'
        'libsoup3'
        'openssl'
        'systemd-libs'
        'webkit2gtk-4.1')
makedepends=('cargo'
            'git'
            'nodejs'
            'npm'
            'yarn')
conflicts=('beaver-notes' 'beaver-notes-bin')
provides=('beaver-notes')
options=('!lto')
source=("git+https://github.com/Beaver-Notes/Beaver-Notes.git#branch=development"
        "beaver-notes.desktop")
sha256sums=('SKIP'
            'SKIP')

pkgver() {
	cd "${srcdir}/Beaver-Notes"
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
	cd "Beaver-Notes"
	export RUSTUP_TOOLCHAIN=stable

	# 安装前端依赖（仓库使用 yarn 1，lockfile 已锁定版本）
	yarn install --frozen-lockfile

	# 预先拉取 Rust 依赖（Tauri 后端）
	cargo fetch --locked --manifest-path src-tauri/Cargo.toml --target "$(rustc --print host-tuple)"
}

build() {
	cd "Beaver-Notes"
	export RUSTUP_TOOLCHAIN=stable

	# Tauri 2 构建：只编二进制，不生成 deb/rpm/AppImage 等打包产物
	CI=true yarn tauri build --no-bundle --ci
}

package() {
	cd "Beaver-Notes"

	# 二进制
	install -Dm 755 src-tauri/target/release/beaver-notes "$pkgdir"/usr/bin/beaver-notes

	# 桌面文件
	install -Dm 644 ../beaver-notes.desktop "$pkgdir"/usr/share/applications/beaver-notes.desktop

	# 图标（buildResources/icon.png 是 512x512）
	install -Dm 644 buildResources/icon.png "$pkgdir"/usr/share/icons/hicolor/512x512/apps/beaver-notes.png

	# AppStream 元数据
	install -Dm 644 flatpak/com.beavernotes.beavernotes.metainfo.xml \
		"$pkgdir"/usr/share/metainfo/com.beavernotes.beavernotes.metainfo.xml

	# 许可证
	install -Dm 644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: crowforkotlin <crowforkotlin@gmail.com>
pkgname=claude-ctl
pkgver=0.1.1
pkgrel=1
pkgdesc='Desktop GUI for editing native Claude Code configuration files'
arch=('x86_64' 'aarch64')
url='https://github.com/crowforkotlin/claude-ctl'
license=('custom')
depends=('gtk3' 'webkit2gtk-4.1' 'libsoup3' 'dbus' 'glibc' 'gcc-libs')
makedepends=('bun' 'cargo')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('e2ee64cbe5ac5cc831c8fbbe9ea664e2a61c8d06a69de11425ef846eb22ace43')
options=('!debug')

build() {
    cd "$pkgname-$pkgver"

    # makepkg 的 -flto=auto 会把 C 依赖编成 GIMPLE-only 目标文件（只有 .gnu.lto 段），
    # 而 rustc 现在默认用自带的 ld.lld 链接，liblto_plugin 物化不了它们，
    # 表现为 ring 等 C 符号 undefined。Rust 侧 LTO 由 profile.release 的 lto=true 负责。
    export CFLAGS="${CFLAGS//-flto=auto/}" CXXFLAGS="${CXXFLAGS//-flto=auto/}" LDFLAGS="${LDFLAGS//-flto=auto/}"

    # 前端产物必须先生成：tauri::generate_context! 在编译期读取 ../dist。
    # extra/bun 落后于仓库 web/bun.lock 的 lockfileVersion 2，读不了就退回自动解析。
    (cd web && (bun install --frozen-lockfile || bun install) && bun run build)

    # custom-protocol 不能省：tauri::is_dev() = !cfg!(feature = "custom-protocol")，
    # 少了它编出来的是 dev 模式二进制，运行时去连 devUrl（127.0.0.1:1420）而不是内嵌前端，
    # 装完打开就是「无法连接 127.0.0.1」。tauri CLI 的 tauri build 同样会加这一项。
    cargo build --release --locked --features tauri/custom-protocol \
        --manifest-path src-tauri/Cargo.toml
}

package() {
    cd "$pkgname-$pkgver"

    install -Dm755 target/release/claude-ctl "$pkgdir/usr/bin/claude-ctl"

    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/claude-ctl.desktop" <<-'EOF'
	[Desktop Entry]
	Type=Application
	Name=claude-ctl
	Comment=Edit native Claude Code configuration files
	Exec=claude-ctl
	Icon=claude-ctl
	Terminal=false
	Categories=Utility;
	StartupWMClass=claude-ctl
	EOF

    # 目录名必须是 hicolor/index.theme 里真实存在的尺寸，
    # 否则 hicolor 主题不会索引这些图标（hicolor/32/apps 这类名字是无效的）。
    local pair
    for pair in 32x32:32x32 64x64:64x64 128x128:128x128 256x256:128x128@2x 512x512:icon; do
        install -Dm644 "src-tauri/icons/${pair#*:}.png" \
            "$pkgdir/usr/share/icons/hicolor/${pair%%:*}/apps/claude-ctl.png"
    done
}

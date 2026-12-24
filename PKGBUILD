# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=mihomehub
_pkgname=MiHomeHub
pkgver=1.1.7
pkgrel=1
pkgdesc="Mijia Control Center · A desktop smart home control application based on Avalonia.米家控制中心 · 一款基于Avalonia的桌面智能家居控制应用"
arch=('x86_64')
url="https://feiyux.cn/app/mihomehub"
_ghurl="https://github.com/Feiyudevs/MiHomeHub"
license=('GPL-3.0-only')
depends=(
	'fontconfig'
	'freetype2'
	'libx11'
	'libxkbcommon'
	'libxrandr'
	'libxcursor'
	'libxi'
	'libice'
	'libsm'
	'libdbus'
	'openssl'
	'go2rtc'
)
makedepends=(
	'dotnet-sdk-10.0'
	'npm'
	'gendesk'
	'patch'
)
options=(
	'!strip'
	'!emptydirs'
)
source=(
	"${pkgname}-${pkgver}.tar.gz::${_ghurl}/archive/refs/tags/v${pkgver}.tar.gz"
	"linux-tray.patch"
	"linux-auth-persist.patch"
	"desktopembed-linux.patch"
	"camera-go2rtc-linux.patch"
)
sha256sums=('68d46dd76194549852c49e627bb34656c8074bd93717ffbb0224ef301a4ef81f'
            '8563d7a925e44d132a4ac072459a3c765860172d6c03868b81f0ca12c3c6ad75'
            '84ffb0dbea7e2a800424136adecbc850b3622b8d143ece62872cadd927401c0b'
            '2c5ea6bf0ac24798d46fb97b7d169effe4c3011d7d03040e2008922c047ef9a3'
            'a6bf074576ad52f5ad16eed9bfa65de594360506013f48ac852766b2c7bc75a7')
_get_project_dir() {
	printf '%s\n' "${srcdir}/${_pkgname}-${pkgver}"
}
_set_build_cache() {
	export HOME="${srcdir}/.home"
	export XDG_CACHE_HOME="${HOME}/.cache"
	export XDG_CONFIG_HOME="${HOME}/.config"
	export XDG_DATA_HOME="${HOME}/.local/share"
	export XDG_STATE_HOME="${HOME}/.local/state"
	mkdir -p "${HOME}" "${XDG_CACHE_HOME}" "${XDG_CONFIG_HOME}" "${XDG_DATA_HOME}" "${XDG_STATE_HOME}"
}
_set_npm_build_env() {
	_set_build_cache
	export npm_config_cache="${HOME}/.npm_cache"
	export COREPACK_NPM_REGISTRY="${COREPACK_NPM_REGISTRY:-${NPM_CONFIG_REGISTRY:-https://registry.npmjs.org}}"
	export COREPACK_HOME="${HOME}/.corepack"
	export npm_config_audit=false
	export npm_config_allow_remote=all
	local _nodever; _nodever=$(node -v | sed 's/^v//')
	export npm_config_nodedir="${srcdir}/.nvm/versions/node/v${_nodever}"
	export npm_config_registry="${NPM_CONFIG_REGISTRY:-${npm_config_registry:-https://registry.npmjs.org}}"
	mkdir -p "${npm_config_cache}" "${COREPACK_HOME}"
}
makedepends+=('imagemagick')
_generate_icons() {
	_icon_source="$(_get_project_dir)/Assets/logo-macos-1024.png"
	_icon_dir="${pkgdir}/usr/share/icons/hicolor"
	_icon_max=$(magick identify -format '%[fx:min(w,h)]' "${_icon_source}") || return 1
	for _icon_size in 16 24 32 48 64 96 128 256 512 1024; do
		(( _icon_size <= _icon_max )) || continue
		install -d "${_icon_dir}/${_icon_size}x${_icon_size}/apps"
		magick "${_icon_source}" -background none -filter Lanczos -resize "${_icon_size}x${_icon_size}^" \
			-gravity center -extent "${_icon_size}x${_icon_size}" -strip \
			-define png:compression-level=9 "${_icon_dir}/${_icon_size}x${_icon_size}/apps/${pkgname}.png"
	done
}
prepare() {
	cd "$(_get_project_dir)"
	rm -f Services/LinuxTrayIcon.cs 2>/dev/null || true
	patch -Np1 -i "${srcdir}/linux-tray.patch"
	patch -Np1 -i "${srcdir}/linux-auth-persist.patch"
	patch -Np1 -i "${srcdir}/desktopembed-linux.patch"
	patch -Np1 -i "${srcdir}/camera-go2rtc-linux.patch"
	rm -f global.json
	sed -i '/<PackageReference Include="Avalonia.Svg.Skia"/a\    <PackageReference Include="SkiaSharp.NativeAssets.Linux" Version="3.116.1" />' MiHomeHub.csproj
	sed -i '/public static bool IsEnabled()/,/public static bool Apply/ { /return Command/i\        if (!OperatingSystem.IsWindows()) return false;
	}' Services/Windows/StartupRegistration.cs
	sed -i '/public static bool Apply/,/public static void Sync/ { /var cmd = Command;/i\        if (!OperatingSystem.IsWindows())\n        {\n            _lastError = "Linux 暂不支持在应用内设置开机启动";\n            return false;\n        }
	}' Services/Windows/StartupRegistration.cs
	sed -i '/public static void Sync/,/最近一次开机启动注册失败/ { /if (!AppSettingsStore.AutoStart)/i\            if (!OperatingSystem.IsWindows()) return;
	}' Services/Windows/StartupRegistration.cs
	gendesk -q -f -n \
		--pkgname="${pkgname}" \
		--pkgdesc="${pkgdesc}" \
		--categories="Network" \
		--name="${_pkgname}" \
		--exec="${pkgname} %U"
	_set_npm_build_env
	cd web3d
	sed -i "s|https://registry.npmmirror.com/|${npm_config_registry%/}/|g" package-lock.json
	npm ci
	npm run build
}
build() {
	cd "$(_get_project_dir)"
	export DOTNET_CLI_TELEMETRY_OPTOUT=1
	export DOTNET_NOLOGO=1
	dotnet publish "${_pkgname}.csproj" -c Release -r linux-x64 \
		--self-contained true \
		-p:PublishSingleFile=true \
		-p:EnableCompressionInSingleFile=true \
		-p:IncludeNativeLibrariesForSelfExtract=true \
		-p:DebugType=none \
		-p:DebugSymbols=false \
		-o publish
}
package() {
	_app_dir="$(_get_project_dir)"
	install -Dm755 "${_app_dir}/publish/${_pkgname}" -t "${pkgdir}/usr/lib/${pkgname}"
	install -Dm644 "${_app_dir}/publish/${_pkgname}.settings.json" -t "${pkgdir}/usr/lib/${pkgname}"
	install -Dm755 -d "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${pkgname}"
	install -Dm644 "${_app_dir}/${pkgname}.desktop" -t "${pkgdir}/usr/share/applications"
	_generate_icons
	install -Dm644 "${_app_dir}/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
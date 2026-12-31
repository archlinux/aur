# Maintainer: snapetech <slskdn@proton.me>
# slskdn - Unofficial slskd fork with batteries-included Soulseek features (build from source)
pkgname=slskdn
_pkgname=slskd
pkgver=2026121619.slskdn.362
_release_tag=v2026121619-slskdn.362
pkgrel=9
_archive_root="slskdN-${pkgver//.slskdn/-slskdn}"
pkgdesc="Unofficial slskd fork. Public DHT on by default exposes your IP address and port. See slskd.yml to opt out."
arch=('x86_64' 'aarch64')
url="https://github.com/snapetech-org/slskdN"
license=('AGPL-3.0-or-later')
depends=('gcc-libs' 'glibc' 'icu' 'krb5' 'openssl' 'zlib' 'yt-dlp')
makedepends=('nodejs' 'pnpm')
_dotnet_sdk_version=11.0.101
optdepends=(
    'docker: for containerized deployment'
    'ffmpeg: for audio decoding and SongID media handling'
    'python: for SongID Python tooling'
    'python-torchaudio: optional enhancement for advanced Python-based fingerprint and analysis workflows in SongID'
)
provides=('slskdn')
conflicts=('slskd' 'slskd-bin' 'slskdN-bin')
backup=('etc/slskd/slskd.yml')
install=slskd.install
source=(
    "${pkgname}-${pkgver}.tar.gz::https://github.com/snapetech-org/slskdN/archive/refs/tags/${_release_tag}.tar.gz"
    "slskd.service"
    "slskd.yml"
    "slskd.sysusers"
    "slskd.tmpfiles"
)
# Use a pinned SDK until the distribution can supply the required feature band.
source_x86_64=("https://builds.dotnet.microsoft.com/dotnet/Sdk/${_dotnet_sdk_version}/dotnet-sdk-${_dotnet_sdk_version}-linux-x64.tar.gz")
source_aarch64=("https://builds.dotnet.microsoft.com/dotnet/Sdk/${_dotnet_sdk_version}/dotnet-sdk-${_dotnet_sdk_version}-linux-arm64.tar.gz")
sha512sums_x86_64=('295c0ef8402bc44557afca3ec502aae5cff0fd3b0311e3aa617b15b04d5346bec039012c109fc27f116ab4db2b96f3af0846d72b38dfc5fd7d1aa2c0fc2d6c06')
sha512sums_aarch64=('cb8d2352cd729ecfdbf77df0f4fcd35304913bf4a6ad446c07a83b88190a51ec95a643372deca51e5d5ae24a7e539f347daefb7f8b3a20daf7c84d7d6847de7e')
noextract=("dotnet-sdk-${_dotnet_sdk_version}-linux-x64.tar.gz" "dotnet-sdk-${_dotnet_sdk_version}-linux-arm64.tar.gz")

# Pin the release archive as well as every local packaging file.
sha256sums=('b83516a969f1bcdd23ddc15a58047681890c21a3c1d869fe7a57e88faec3940b' '4762d43552e68bd8eee67f39b06bbddd1a927ac0c62a32bf8ce8037c2a48abc7' '69e093f05093e5a2fb4c9ddea3795a6c5af39a8005ef584e8f12ce5109b3500c' '28b6c2c8d969a91bc8b5ae3e7289562928fff39ed07b92973e5b93fa45033056' '54078d5ecdfab507616a7b0367da733f1cbb5c2649ed5f43f35382fd14e47b6d')

build() {
    cd "${srcdir}/${_archive_root}"

    local _rid
    case "${CARCH}" in
        x86_64)
            _rid=linux-x64
            ;;
        aarch64)
            _rid=linux-arm64
            ;;
        *)
            echo "Unsupported Arch build architecture: ${CARCH}" >&2
            return 1
            ;;
    esac

    export DOTNET_ROOT="${srcdir}/dotnet-sdk"
    mkdir -p "$DOTNET_ROOT"
    tar -xzf "${srcdir}/dotnet-sdk-${_dotnet_sdk_version}-${_rid}.tar.gz" -C "$DOTNET_ROOT"
    export PATH="$DOTNET_ROOT:$PATH"

    pnpm install --frozen-lockfile
    DISABLE_ESLINT_PLUGIN=true pnpm --filter @slskdn/web build

    rm -rf src/slskd/obj src/slskd/bin publish
    _version="${pkgver//.slskdn/-slskdn}"
    if [[ "${pkgver}" =~ ^([0-9]{10})\.slskdn\.([0-9]+)$ ]]; then
        _dotnet_version="0.0.0-slskdn.${BASH_REMATCH[1]}.${BASH_REMATCH[2]}"
    else
        _dotnet_version="${_version}"
    fi
    dotnet publish src/slskd/slskd.csproj \
        -c Release \
        -o publish \
        --self-contained true \
        -r "${_rid}" \
        -p:Version="$_dotnet_version" \
        -p:InformationalVersion="$_version" \
        -p:PackageVersion="$_dotnet_version" \
        -p:AllowMissingPrunePackageData=true

    dotnet publish src/slskdN.VpnAgent/slskdN-vpn-agent.csproj \
        -c Release \
        -o publish-vpn-agent \
        --self-contained true \
        -r "${_rid}" \
        -p:PublishSingleFile=true \
        -p:Version="$_dotnet_version" \
        -p:InformationalVersion="$_version" \
        -p:PackageVersion="$_dotnet_version"
}

package() {
    cd "${srcdir}/${_archive_root}"

    local app_root="${pkgdir}/usr/lib/${_pkgname}"
    local release_root="${app_root}/releases/${pkgver}"

    install -dm755 "${release_root}"
    cp -r publish/* "${release_root}/"

    install -dm755 "${release_root}/wwwroot"
    cp -r src/web/build/* "${release_root}/wwwroot/"

    chmod -R u=rwX,go=rX "${release_root}"
    chmod 755 "${release_root}/slskd"
    ln -sfn "releases/${pkgver}" "${app_root}/current"

    cat > "${app_root}/slskd" <<'EOF'
#!/bin/sh
exec /usr/lib/slskd/current/slskd "$@"
EOF
    chmod 755 "${app_root}/slskd"

    install -dm755 "${pkgdir}/usr/bin"
    ln -sf "/usr/lib/${_pkgname}/slskd" "${pkgdir}/usr/bin/${_pkgname}"

    install -Dm644 "${srcdir}/slskd.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"
    install -Dm644 "${srcdir}/slskd.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
    install -Dm644 "${srcdir}/slskd.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${_pkgname}.conf"
    install -Dm600 "${srcdir}/slskd.yml" "${pkgdir}/etc/${_pkgname}/${_pkgname}.yml"

    install -Dm755 "publish-vpn-agent/slskdN-vpn-agent" "${pkgdir}/usr/bin/slskdN-vpn-agent"
    install_vpn_unit "src/slskdN.VpnAgent/systemd/slskdN-vpn-split.service" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-split.service"
    install_vpn_unit "src/slskdN.VpnAgent/systemd/slskdN-vpn-ingress.service" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-ingress.service"
    install -Dm644 "src/slskdN.VpnAgent/systemd/slskdN-vpn-ingress-renew.service" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-ingress-renew.service"
    install -Dm644 "src/slskdN.VpnAgent/systemd/slskdN-vpn-ingress-renew.timer" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-ingress-renew.timer"
    install_vpn_unit "src/slskdN.VpnAgent/systemd/slskdN-vpn-gluetun-compat.service" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-gluetun-compat.service"
    install_vpn_unit "src/slskdN.VpnAgent/systemd/slskdN-vpn-watchdog.service" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-watchdog.service"
    install -Dm644 "src/slskdN.VpnAgent/systemd/slskdN-vpn-watchdog.timer" "${pkgdir}/usr/lib/systemd/system/slskdN-vpn-watchdog.timer"

    install -dm750 "${pkgdir}/var/lib/${_pkgname}"
    install -dm750 "${pkgdir}/var/lib/${_pkgname}/downloads"
    install -dm750 "${pkgdir}/var/lib/${_pkgname}/incomplete"
    install -dm755 "${pkgdir}/var/lib/slskdN-vpn"
}

install_vpn_unit() {
    local src="$1"
    local dst="$2"

    install -Dm644 "$src" "$dst"
    sed -i \
        -e 's#/usr/local/bin/slskdN-vpn-agent#/usr/bin/slskdN-vpn-agent#g' \
        -e 's#slskdN\.service#slskd.service#g' \
        -e '/^Environment=SLSKDN_CONFIG=/d' \
        -e '/^Environment=SLSKDN_SERVICE_USER=/d' \
        -e '/^Environment=SLSKDN_PROCESS_NAME=/d' \
        -e '/^Environment=SLSKDN_SERVICE_NAME=/d' \
        "$dst"
    sed -i '/^\[Service\]/a Environment=SLSKDN_CONFIG=/etc/slskd/slskd.yml\nEnvironment=SLSKDN_SERVICE_USER=slskd\nEnvironment=SLSKDN_PROCESS_NAME=slskd\nEnvironment=SLSKDN_SERVICE_NAME=slskd' "$dst"
}

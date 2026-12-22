# Maintainer: theorangeguo
# Packaging Repo: https://github.com/theorangeguo/aur-packages/tree/main/packages/cpa-manager-plus-bin
pkgname=cpa-manager-plus-bin
pkgver=1.14.14
pkgrel=2
pkgdesc=Management\ panel\ and\ analytics\ server\ for\ CLIProxyAPI
arch=(x86_64 aarch64 )
url=https://github.com/seakee/CPA-Manager-Plus
license=(MIT )
depends=()
makedepends=()
checkdepends=()
optdepends=(cli-proxy-api:\ local\ CLIProxyAPI\ backend\ for\ management\ and\ usage\ collection )
options=(\!strip )
provides=(cpa-manager-plus )
conflicts=(cpa-manager-plus cpa-manager cpa )
validpgpkeys=()
install=cpa-manager-plus-bin.install
source=(cpa-manager-plus.env.example cpa-manager-plus.service )
sha256sums=('d3a612277579023580d18391c54c529029d21d4d971a4fe34b39c2b90a90d196'
            '6d31dd15f87463d748b400dc0f00a07ec0f700de213dc4eaaaabdbe2e4135f35')
sha256sums_x86_64=('8df0843726652a02185df530c78faf8eac208bfa3c04d5f67f8d8b1f4a947517')
sha256sums_aarch64=('7ddd3144407ecf94876f7178dfcef68f2811412ea244ada07aa61ad716b2c215')
source_x86_64=(cpa-manager-plus-bin-1.14.14-x86_64.tar.gz::https://github.com/cpamp-hq/cpamp/releases/download/v1.14.14/cpa-manager-plus_v1.14.14_linux_amd64.tar.gz )
source_aarch64=(cpa-manager-plus-bin-1.14.14-aarch64.tar.gz::https://github.com/cpamp-hq/cpamp/releases/download/v1.14.14/cpa-manager-plus_v1.14.14_linux_arm64.tar.gz )

_binary_source_path=\*/cpa-manager-plus
_install_bin_path=/usr/bin/cpa-manager-plus
_wrapper_source_path=''
_wrapper_install_path=''
_wrapper_mode=755
_service_file=cpa-manager-plus.service
_service_install_path=/usr/lib/systemd/user/cpa-manager-plus.service
_doc_files=(cpa-manager-plus.env.example \*/README.md \*/README_CN.md \*/docs )
_license_files=(\*/LICENSE )
_share_dirs=()


package() {
    _resolve_required_source_file() {
        local pattern=$1
        local matches=()
        local nullglob_was_set=false

        shopt -q nullglob && nullglob_was_set=true
        shopt -s nullglob
        matches=("${srcdir}"/$pattern)
        [ "$nullglob_was_set" = true ] || shopt -u nullglob

        if [ "${#matches[@]}" -ne 1 ]; then
            printf 'Expected exactly one source match for pattern %s, found %s\n' "$pattern" "${#matches[@]}" >&2
            return 1
        fi

        [ -f "${matches[0]}" ] || {
            printf 'Matched source is not a file: %s\n' "${matches[0]}" >&2
            return 1
        }

        printf '%s\n' "${matches[0]}"
    }

    _install_optional_source_files() {
        local pattern=$1
        local target_dir=$2
        local mode=$3
        local matches=()
        local matched_file
        local nullglob_was_set=false

        shopt -q nullglob && nullglob_was_set=true
        shopt -s nullglob
        matches=("${srcdir}"/$pattern)
        [ "$nullglob_was_set" = true ] || shopt -u nullglob

        for matched_file in "${matches[@]}"; do
            [ -f "$matched_file" ] || continue
            install -Dm"$mode" "$matched_file" "${pkgdir}${target_dir}/$(basename "$matched_file")"
        done
    }

    local binary_source_file
    binary_source_file=$(_resolve_required_source_file "${_binary_source_path}")
    install -Dm755 "$binary_source_file" "${pkgdir}${_install_bin_path}"

    if [ -n "${_wrapper_source_path}" ] && [ -n "${_wrapper_install_path}" ]; then
        local wrapper_source_file
        wrapper_source_file=$(_resolve_required_source_file "${_wrapper_source_path}")
        install -Dm${_wrapper_mode} "$wrapper_source_file" "${pkgdir}${_wrapper_install_path}"
    fi

    local doc_file
    for doc_file in "${_doc_files[@]}"; do
        _install_optional_source_files "$doc_file" "/usr/share/doc/${pkgname}" 644
    done

    local license_file
    for license_file in "${_license_files[@]}"; do
        _install_optional_source_files "$license_file" "/usr/share/licenses/${pkgname}" 644
    done

    local share_spec share_src share_dest share_source_dir
    for share_spec in "${_share_dirs[@]}"; do
        share_src="${share_spec%%:*}"
        share_dest="${share_spec#*:}"
        share_source_dir="${srcdir}/${share_src}"
        [ -d "${share_source_dir}" ] || { printf 'Expected directory for share entry: %s\n' "${share_src}" >&2; return 1; }
        install -dm755 "${pkgdir}${share_dest}"
        cp -a "${share_source_dir}/." "${pkgdir}${share_dest}/"
    done

    if [ -n "${_service_file}" ] && [ -f "${srcdir}/${_service_file}" ]; then
        install -Dm644 "${srcdir}/${_service_file}" "${pkgdir}${_service_install_path}"
    fi
}

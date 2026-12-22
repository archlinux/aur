# Maintainer: theorangeguo
# Packaging Repo: https://github.com/theorangeguo/aur-packages/tree/main/packages/antigravity-server-bin
pkgname=antigravity-server-bin
pkgver=5.0.8
pkgrel=1
pkgdesc=Headless\ server\ and\ browser\ dashboard\ for\ Antigravity\ Account\ Manager
arch=(x86_64 )
url=https://github.com/lbjlaq/Antigravity-Manager
license=(custom:CC-BY-NC-SA-4.0 )
depends=(glibc gcc-libs glib2 gtk3 gdk-pixbuf2 webkit2gtk-4.1 libsoup3 )
makedepends=()
checkdepends=()
optdepends=()
options=(\!strip )
provides=(antigravity-server )
conflicts=(antigravity-server )
validpgpkeys=()
install=antigravity-server-bin.install
source=(LICENSE antigravity-server.service )
sha256sums=('6f0afc78b16f446941c6201dcc0a53e1d19dcb96b9fc2ccb497b1bf029aa3512'
            '4b47d86e60e697f8dc4e02f9430f26adea4e4ace4d2beac25d0c10013af9011a')
sha256sums_x86_64=('ac68e620ff3360cf5208611e3d7820acb51d44cd0d59609da648c1f4240c8678')
source_x86_64=(antigravity-server-bin-5.0.8-x86_64.tar.gz::https://github.com/lbjlaq/Antigravity-Manager/releases/download/v5.0.8/antigravity-server-linux-x86_64.tar.gz )

_binary_source_path=antigravity-server
_install_bin_path=/usr/bin/antigravity-server
_wrapper_source_path=''
_wrapper_install_path=''
_wrapper_mode=755
_service_file=antigravity-server.service
_service_install_path=/usr/lib/systemd/user/antigravity-server.service
_doc_files=()
_license_files=(LICENSE )
_share_dirs=(dist:/usr/share/antigravity/dist )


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

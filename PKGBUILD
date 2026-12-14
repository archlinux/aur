# Maintainer: Your Name <you@example.com>

pkgname=easydiffusion-bin
pkgver=3.0.16
pkgrel=1
pkgdesc='Easy Diffusion AI image generator (upstream Linux release installer)'
arch=('x86_64' 'aarch64')
url='https://github.com/easydiffusion/easydiffusion'
license=('custom')
depends=('bash' 'bzip2' 'coreutils' 'curl' 'git' 'grep' 'tar' 'which')
provides=('easydiffusion')
conflicts=('easydiffusion')
source=("Easy-Diffusion-Linux-${pkgver}.zip::${url}/releases/download/v${pkgver}/Easy-Diffusion-Linux.zip")
sha256sums=('cb72814b94432716c2c2a720dc2b9b520a7377e702ed989bce2433d78a4ea067')

package() {
    local _appdir="${pkgdir}/opt/easydiffusion"

    install -dm755 "${_appdir}" "${pkgdir}/usr/bin"
    cp -a "${srcdir}/easy-diffusion/." "${_appdir}/"

    # The downloaded ZIP is a bootstrap installer; it must run in a
    # per-user writable directory, not directly from /opt.
    chmod 755 "${_appdir}/start.sh" \
              "${_appdir}/scripts/bootstrap.sh" \
              "${_appdir}/scripts/on_env_start.sh"
    printf '%s\n' "${pkgver}-${pkgrel}" > "${_appdir}/.aur-package-version"

    install -Dm644 "${_appdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${_appdir}/CreativeML Open RAIL-M License" \
        "${pkgdir}/usr/share/licenses/${pkgname}/CreativeML-Open-RAIL-M"

    cat > "${pkgdir}/usr/bin/easydiffusion" <<'LAUNCHER'
#!/usr/bin/env bash
set -euo pipefail

seed_dir=/opt/easydiffusion
work_dir="${XDG_DATA_HOME:-${HOME}/.local/share}/easydiffusion"
installed_version="$(<"${seed_dir}/.aur-package-version")"
version_file="${work_dir}/.aur-package-version"

# Copy the packaged bootstrap files only on first run or package upgrade.
# The upstream installer creates/updates other files in this directory.
if [[ ! -f "${version_file}" ]] || [[ "$(<"${version_file}")" != "${installed_version}" ]]; then
    mkdir -p "${work_dir}/scripts"

    for filename in start.sh scripts/bootstrap.sh scripts/on_env_start.sh scripts/functions.sh; do
        install -m755 "${seed_dir}/${filename}" "${work_dir}/${filename}"
    done

    if [[ ! -e "${work_dir}/scripts/install_status.txt" ]]; then
        : > "${work_dir}/scripts/install_status.txt"
    fi
    if [[ ! -e "${work_dir}/scripts/config.yaml.sample" ]]; then
        install -m644 "${seed_dir}/scripts/config.yaml.sample" \
            "${work_dir}/scripts/config.yaml.sample"
    fi
    printf '%s\n' "${installed_version}" > "${version_file}"
fi

cd "${work_dir}"
exec bash ./start.sh "$@"
LAUNCHER
    chmod 755 "${pkgdir}/usr/bin/easydiffusion"
}

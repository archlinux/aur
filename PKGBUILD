#!/hint/bash
# SPDX-FileCopyrightText: Arch Linux contributors
# SPDX-License-Identifier: 0BSD
# shellcheck disable=SC2034,SC2154
# Maintainer: Freso <archlinux@freso.dk>
_pkgname=SteamTokenDumper
pkgname=${_pkgname,,}-bin
pkgver=2026.12.02
pkgrel=3
pkgdesc='Steam token dumper for SteamDB'
arch=('x86_64' 'x86_64_v3')
url='https://steamdb.info/tokendumper/'
license=('MIT')
backup=("opt/${pkgname%-bin}/$_pkgname.config.ini")
makedepends=('coreutils')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=(!strip)
source=("${pkgname%-bin}.sh")
source_x86_64=("${_pkgname}-${pkgver}-linux-x64.tar.gz::https://github.com/SteamDatabase/${_pkgname}/releases/download/${pkgver}/${_pkgname}-linux-x64.tar.gz")
source_x86_64_v3=("${source_x86_64[@]}")
sha256sums=('1426a5ebfbb88601fd9844f70492fe0ff8d8f7e1992edc483ae69aa909fd880b')
sha256sums_x86_64=('90f0771e600d7689d5736eab1cf3598e4b054d94ce2869bedcf60870b8aac1e7')
sha256sums_x86_64_v3=('90f0771e600d7689d5736eab1cf3598e4b054d94ce2869bedcf60870b8aac1e7')

package(){
    depends=(
        'glibc'
        'libgcc_s.so=1-64'
        'libstdc++.so=6-64'
        'sh'
    )
    optdepends=('unionfs-fuse: mounting user writable settings etc. directory')

    install -Dm755 SteamTokenDumper "${pkgdir}/opt/${pkgname%-bin}/SteamTokenDumper"
    install -Dm644 SteamTokenDumper.config.ini "${pkgdir}/opt/${pkgname%-bin}/SteamTokenDumper.config.ini"
    install -Dm644 LICENSE.txt "${pkgdir}/usr/share/licenses/${pkgname%-bin}/LICENSE.txt"
    install -Dm755 "${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
}

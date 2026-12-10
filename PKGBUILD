# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=easytier-nightly-bin
pkgver=2.7.1.r20261205.d6a1b6d
pkgrel=1
pkgdesc="Mesh VPN with WireGuard support (nightly, prebuilt core/cli/web)"
arch=('x86_64' 'aarch64' 'riscv64' 'loong64')
url="https://github.com/EasyTier/EasyTier"
license=('LGPL-3.0-only')
# 上游 zip 内全部是静态链接的二进制（readelf -d 无 NEEDED），不需要 depends
provides=("easytier=${pkgver}" "easytier-core=${pkgver}" "easytier-cli=${pkgver}" "easytier-web=${pkgver}")
conflicts=('easytier' 'easytier-core' 'easytier-cli' 'easytier-web' 'easytier-bin' 'easytier-git' 'easytier-core-git' 'easytier-cli-git' 'easytier-web-git' 'easytier-pre-bin')
options=('!strip' '!debug')
# zip 由 prepare() 用 bsdtar 解包，不依赖 unzip
noextract=("${pkgname}-x86_64-${pkgver}-${pkgrel}.zip"
           "${pkgname}-aarch64-${pkgver}-${pkgrel}.zip"
           "${pkgname}-riscv64-${pkgver}-${pkgrel}.zip"
           "${pkgname}-loong64-${pkgver}-${pkgrel}.zip")

# 上游滚动的 `nightly` 发布，版本为「基准版本.r提交日期.短哈希」。
# 资产文件名固定为上一个发布版，必须用 :: 别名加版本与 pkgrel 破除 SRCDEST 缓存；
# URL 保持字面量（不含 shell 变量），updater 才能改写 source 字段。
source=('LICENSE' 'easytier@.service' 'easytier.sysusers' 'easytier.tmpfiles' 'config.example.toml')
source_x86_64=("${pkgname}-x86_64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-x86_64-v2.7.1.zip")
source_aarch64=("${pkgname}-aarch64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-aarch64-v2.7.1.zip")
source_riscv64=("${pkgname}-riscv64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-riscv64-v2.7.1.zip")
source_loong64=("${pkgname}-loong64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-loongarch64-v2.7.1.zip")
b2sums=('4f97bb19f3d6aa5af71bec5a070b4317c0742069d23f591092e435ff8805788f7279524a1bb8a10e67a1013e0391e4a719bb8d89ccdae728b4eb134d7697a3c8'
        'b356b72070939039a9915267453e6f60eef96ed686b75f707ccef4398e4c1254f10a9e8497003dd9f884af0b8d70581ddf54ae3ea468bb633e5e003ab62739d5'
        '58eb310898f44b6f9a46a0b2bea09ea0bc910decda35a7429bb237187981b9a97174e02f788b15c34fab49e26beba84f25c30e93b93a1531bc194fae696e6fd4'
        '5a8d815a9dfb7d4316349b34ed3e0074b9b5c93cae5bb1aa5f7e80e864c18bd1fe026909b514833714f0ecb0915d838c4858cc2f70fb25aa1484b72216ef13fd'
        '7d3fce3349bf8a007973c9102b47f628cc693b4323a955d60aa8a5b1d639abd1dc2cf6f565e7f16a1552c1e5f9a0a3755c722418a2fe83d3d70f5c7670aad37e')
b2sums_x86_64=('1df8d3f1f4a5766ed357d4f9eb0899ba0be05362e984de5d767122de3d60e79876f73b6e6b492eb6edd3fe4db326aa622a72530200f79886d8e40b506123c18c')
b2sums_aarch64=('6641fdf702396d1ec907a666339f2e7be3d4e7dbe9ffd6505600f32d7ecf0500003cbdf96d839544f9afb22867e07e86a759da42de4283d9b48db3808fba0f85')
b2sums_riscv64=('d931871da682f9a2dc05bc65ebe267064fa29a5185a383c5848d1291edbff687c861558e12664c5fc0a83d4ac9cf5995b46bba94b691a0e13e30c207eb02da8d')
b2sums_loong64=('7fb98ac6288f2b20ee80914134e6e216302e8ddd86a42d1a3faa778830e7bacd8a5542fa2957d1ee725f5982b5aa8f9f49a600ddfac1eda4afc10672758283e9')

case "${CARCH}" in
    loong64) _upstream_arch=loongarch64 ;;
    *) _upstream_arch="${CARCH}" ;;
esac

prepare() {
    bsdtar -xf "${srcdir}/${pkgname}-${CARCH}-${pkgver}-${pkgrel}.zip" -C "${srcdir}"
}

build() {
    cd "${srcdir}/easytier-linux-${_upstream_arch}"
    install -d completions
    # 二进制与构建机同架构，直接运行即可生成补全
    local _shell
    for _shell in bash fish zsh nu elvish; do
        ./easytier-core --gen-autocomplete "${_shell}" > "completions/core.${_shell}"
        ./easytier-cli gen-autocomplete "${_shell}" > "completions/cli.${_shell}"
    done
}

package() {
    cd "${srcdir}/easytier-linux-${_upstream_arch}"
    install -Dm755 easytier-core easytier-cli easytier-web easytier-web-embed -t "${pkgdir}/usr/bin"

    local _bin
    for _bin in core cli; do
        install -Dm644 "completions/${_bin}.bash" "${pkgdir}/usr/share/bash-completion/completions/easytier-${_bin}"
        install -Dm644 "completions/${_bin}.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/easytier-${_bin}.fish"
        install -Dm644 "completions/${_bin}.zsh" "${pkgdir}/usr/share/zsh/site-functions/_easytier-${_bin}"
        install -Dm644 "completions/${_bin}.nu" "${pkgdir}/usr/share/nushell/vendor/autoload/easytier-${_bin}.nu"
        install -Dm644 "completions/${_bin}.elvish" "${pkgdir}/usr/share/elvish/lib/easytier-${_bin}.elv"
    done

    cd "${srcdir}"
    install -Dm644 easytier@.service -t "${pkgdir}/usr/lib/systemd/system"
    install -Dm644 easytier.sysusers "${pkgdir}/usr/lib/sysusers.d/easytier.conf"
    install -Dm644 easytier.tmpfiles "${pkgdir}/usr/lib/tmpfiles.d/easytier.conf"
    install -Dm644 config.example.toml "${pkgdir}/usr/share/doc/${pkgname}/config.example.toml"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

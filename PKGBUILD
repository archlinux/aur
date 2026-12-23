# Maintainer: logan_reed <liulingzhang.work@icloud.com>

pkgname=easytier-nightly-bin
pkgver=2.7.1.r20261222.2341542
pkgrel=2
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
source_x86_64=("${pkgname}-x86_64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-x86_64-v2.7.2.zip")
source_aarch64=("${pkgname}-aarch64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-aarch64-v2.7.2.zip")
source_riscv64=("${pkgname}-riscv64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-riscv64-v2.7.2.zip")
source_loong64=("${pkgname}-loong64-${pkgver}-${pkgrel}.zip::https://github.com/EasyTier/EasyTier/releases/download/nightly/easytier-linux-loongarch64-v2.7.2.zip")
b2sums=('4f97bb19f3d6aa5af71bec5a070b4317c0742069d23f591092e435ff8805788f7279524a1bb8a10e67a1013e0391e4a719bb8d89ccdae728b4eb134d7697a3c8'
        'b356b72070939039a9915267453e6f60eef96ed686b75f707ccef4398e4c1254f10a9e8497003dd9f884af0b8d70581ddf54ae3ea468bb633e5e003ab62739d5'
        '58eb310898f44b6f9a46a0b2bea09ea0bc910decda35a7429bb237187981b9a97174e02f788b15c34fab49e26beba84f25c30e93b93a1531bc194fae696e6fd4'
        '5a8d815a9dfb7d4316349b34ed3e0074b9b5c93cae5bb1aa5f7e80e864c18bd1fe026909b514833714f0ecb0915d838c4858cc2f70fb25aa1484b72216ef13fd'
        '7d3fce3349bf8a007973c9102b47f628cc693b4323a955d60aa8a5b1d639abd1dc2cf6f565e7f16a1552c1e5f9a0a3755c722418a2fe83d3d70f5c7670aad37e')
b2sums_x86_64=('98e5ab032776241addc295143d4fdca3f6f2a55997188e2abd201f5083641bd127f29c52e93259f6faf8af7a6f532e38e69ab099c2cf00e7f6032997c2487ddd')
b2sums_aarch64=('f56e85e5ed1928dddc5ae2e14608773b7eaea54df780caf9457826c2dcbba249c23d4ca387c875304f2770774984bd69b3edca7cd6d03cef9553b5270a6c1c0c')
b2sums_riscv64=('64b6f9ce2da6ccfa60db0eeb60db8cdff06dc2ad91e1d6cbe1bd30a0c571f974e78600031a3071c4ab878edc08d7785a93ef33df3856feff991d033770acdd6b')
b2sums_loong64=('d9fefc8ef9b284c00a9108e68ba440d05091a9d61b0813b316d380351a6a4e92434131855b0403c376fe8f1fadeec947cc4abc21d4b0087ced9a88c14f05fe91')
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

# Maintainer: duanluan <duanluan@outlook.com>
#
# AtomCode 是 MIT 开源项目，官方发的是预编译二进制（源码也能自己编），
# 按 docs/aur-packaging-rules.md 第 1 节，预编译产物加 -bin 后缀。
#
# 官方安装脚本把二进制放进 /usr/local/bin 或 ~/.local/bin，并改写 PATH；
# 本包直接装到 /usr/bin/atomcode，由 pacman 管理。
#
# 官方发布版包含闭源请求签名，能通过 `/login` 领取 CodingPlan 免费模型；
# 自己编出来的二进制没有这部分，只能接自己的 API provider。

pkgname=atomcode-bin
_pkgname=atomcode
pkgver=5.2.10
pkgrel=1
pkgdesc='Open-source terminal AI coding agent: connect any LLM, edit code, run commands, verify changes (official prebuilt build)'
arch=('x86_64' 'aarch64')
url='https://atomcode.atomgit.com/'
license=('MIT')
depends=('glibc')
optdepends=(
  'git: git features and /review on git diffs'
  'openssh: git operations over SSH'
)
options=('!strip' '!debug')
_base_url="https://atomgit.com/atomgit_atomcode/atomcode/releases/download"
source=("LICENSE-${pkgver}::https://raw.atomgit.com/atomgit_atomcode/atomcode/raw/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-v${pkgver}-linux-x64.tar.gz::${_base_url}/v${pkgver}/${_pkgname}-v${pkgver}-linux-x64.tar.gz")
source_aarch64=("${_pkgname}-v${pkgver}-linux-arm64.tar.gz::${_base_url}/v${pkgver}/${_pkgname}-v${pkgver}-linux-arm64.tar.gz")
noextract=(
  "${_pkgname}-v${pkgver}-linux-x64.tar.gz"
  "${_pkgname}-v${pkgver}-linux-arm64.tar.gz"
)
sha256sums=('ed8e99eaee0e2c00b0a8802c7235ec792181f54e9d7b157feeafa631b4e93dd8')
sha256sums_x86_64=('666b49ea4e950f6cd93a6f2ab15ba6273aab0500cbef65e439fe10d651c833aa')
sha256sums_aarch64=('faf34eb8210a03e108fbae19150fe60a34083a930314e02f60675c0961d982b5')

package() {
  local _archive _arch _workdir

  case "${CARCH}" in
    x86_64) _arch='x64' ;;
    aarch64) _arch='arm64' ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  # 压缩包里只有一个 atomcode 二进制，解到临时目录后按需使用
  _archive="${srcdir}/${_pkgname}-v${pkgver}-linux-${_arch}.tar.gz"
  _workdir="$(mktemp -d)"
  trap 'rm -rf "${_workdir}"' EXIT
  bsdtar -C "${_workdir}" -xf "${_archive}"
  chmod 0755 "${_workdir}/${_pkgname}"

  install -Dm755 "${_workdir}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

  # 补全脚本由二进制自己生成；交叉编译时二进制在本机跑不起来，跳过即可
  if "${_workdir}/${_pkgname}" completion bash >/dev/null 2>&1; then
    install -Dm644 <("${_workdir}/${_pkgname}" completion bash) \
      "${pkgdir}/usr/share/bash-completion/completions/${_pkgname}"
    install -Dm644 <("${_workdir}/${_pkgname}" completion zsh) \
      "${pkgdir}/usr/share/zsh/site-functions/_${_pkgname}"
    install -Dm644 <("${_workdir}/${_pkgname}" completion fish) \
      "${pkgdir}/usr/share/fish/vendor_completions.d/${_pkgname}.fish"
  else
    printf 'skipping shell completions: the prebuilt binary does not run on this host\n' >&2
  fi

  install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

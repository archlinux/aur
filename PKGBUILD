# Maintainer: duanluan <duanluan@outlook.com>
#
# Tokedex 是 MIT 开源项目。官方对网关（自托管的路由网关，带 dashboard）只发布
# Docker Hub 上的镜像：GitHub Release 没有附件，npm 上也没有网关包（上游的
# prepack 钩子禁止直接发布）。从源码构建要走完整的 pnpm 工作区（约 1180 个依赖，
# dashboard 是 Next.js 静态构建），按 docs/aur-packaging-rules.md 第 1 节，
# 用预编译产物的包加 -bin 后缀。
#
# 镜像里的 /app 只有 dist 和 node_modules，是纯 JS，没有原生模块，用系统 Node
# 就能跑，所以本包不装镜像里的 Node 运行时，只取 /app 所在的那一层。
#
# Docker Hub 取镜像层要带匿名 token，没法写进 source=() 交给 makepkg 下载，
# 所以在 prepare() 里用 curl 取三个文件：tag 对应的多平台清单、当前架构的镜像
# 清单、/app 所在的层，每一个都和下面写死的 sha256 核对过才继续。

pkgname=tokedex-bin
_pkgname=tokedex
pkgver=0.1.11
pkgrel=1
pkgdesc='Self-hosted gateway for language model APIs: routing, token management and a dashboard (official prebuilt build)'
arch=('x86_64' 'aarch64')
url='https://tokedex.artificialanalysis.ai/'
license=('MIT')
# 上游 package.json 的 engines：^22.23.4 || ^24.22.1 || ^26.12.1
depends=('nodejs>=22.23.4')
makedepends=(
  'curl'
  'libarchive'
)
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')

_image='tokedex/gateway'
_registry='https://registry-1.docker.io/v2'
_token_url="https://auth.docker.io/token?service=registry.docker.io&scope=repository:${_image}:pull"
_accept='Accept: application/vnd.oci.image.index.v1+json, application/vnd.docker.distribution.manifest.list.v2+json, application/vnd.oci.image.manifest.v1+json, application/vnd.docker.distribution.manifest.v2+json'

# 下面五个值由 update.sh 从 Docker Hub 取回后改写，都是 64 位十六进制：
# tag ${pkgver} 指向的多平台清单，以及每个架构各自的镜像清单和 /app 所在的层
_index_sha256='7a9d205bac27d1cbcb28c36f65e13732a2558bcc12269d160183476debfd1040'
_manifest_sha256_x86_64='a8667fc896e2bcba40f6dc96c7d5a3a7bd88f65e605253c9f32e2a6b692530ec'
_manifest_sha256_aarch64='9ba004e1bc959135d365c34494aac72676375037b23e1e5bbd9e01a15291a1e8'
_app_layer_sha256_x86_64='0ca97bddb8813793cd2fd1281df187920bf15ece17a25f4fe7e5ab8b8f350d0b'
_app_layer_sha256_aarch64='d9ab93a00771e40b0d1740fba0ccb2dc23525bcabc3f5cfe28282756f84495a8'

# 从 Docker Hub 取一个文件并核对 sha256。镜像层会被重定向到 CDN，curl 跟随重定向时
# 不会把 Authorization 头带到别的主机
_fetch_verified() {
  local expected="$1" output="$2"
  shift 2

  curl -fSL --retry 5 --retry-all-errors \
    -H "Authorization: Bearer ${_token}" -o "${output}" "$@"
  if [[ "$(sha256sum "${output}" | awk '{print $1}')" != "${expected}" ]]; then
    printf 'sha256 mismatch for %s: expected %s\n' "${output}" "${expected}" >&2
    return 1
  fi
}

prepare() {
  local manifest_sha256 app_layer_sha256

  case "${CARCH}" in
    x86_64)
      manifest_sha256="${_manifest_sha256_x86_64}"
      app_layer_sha256="${_app_layer_sha256_x86_64}"
      ;;
    aarch64)
      manifest_sha256="${_manifest_sha256_aarch64}"
      app_layer_sha256="${_app_layer_sha256_aarch64}"
      ;;
    *)
      printf 'unsupported architecture: %s\n' "${CARCH}" >&2
      return 1
      ;;
  esac

  # 匿名拉取 token，有效期 300 秒
  _token="$(curl -fsSL --retry 5 --retry-all-errors "${_token_url}" \
    | grep -oE '"token":"[^"]+"' | cut -d'"' -f4)"
  if [[ -z "${_token}" ]]; then
    printf 'failed to get an anonymous Docker Hub pull token\n' >&2
    return 1
  fi

  # tag 指向的多平台清单：核对之后，再确认当前架构的镜像清单列在它里面
  _fetch_verified "${_index_sha256}" "${srcdir}/index.json" \
    -H "${_accept}" "${_registry}/${_image}/manifests/${pkgver}"
  if ! grep -q "${manifest_sha256}" "${srcdir}/index.json"; then
    printf 'the manifest list of tag %s does not list the pinned %s manifest\n' \
      "${pkgver}" "${CARCH}" >&2
    return 1
  fi

  # 当前架构的镜像清单：核对之后，再确认 /app 所在的层列在它里面
  _fetch_verified "${manifest_sha256}" "${srcdir}/manifest.json" \
    -H "${_accept}" "${_registry}/${_image}/manifests/sha256:${manifest_sha256}"
  if ! grep -q "${app_layer_sha256}" "${srcdir}/manifest.json"; then
    printf 'the pinned %s manifest does not list the pinned /app layer\n' "${CARCH}" >&2
    return 1
  fi

  # /app 所在的层。不改路径、原样解到 image/ 下：层里有两千多个硬链接和一百多个
  # 软链接，保持它们在镜像里的样子
  _fetch_verified "${app_layer_sha256}" "${srcdir}/app-layer.tar.gz" \
    "${_registry}/${_image}/blobs/sha256:${app_layer_sha256}"
  rm -rf "${srcdir}/image"
  install -dm755 "${srcdir}/image"
  bsdtar --no-same-owner -C "${srcdir}/image" -xf "${srcdir}/app-layer.tar.gz"
}

package() {
  local app_root="${pkgdir}/opt/${pkgname}"

  # 上游改了镜像布局就让构建失败，不出空包
  local required_path
  for required_path in \
    "${srcdir}/image/app/dist/cli.js" \
    "${srcdir}/image/app/dist/assets/index.html" \
    "${srcdir}/image/app/node_modules/hono/package.json" \
    "${srcdir}/image/app/LICENSE"; do
    if [[ ! -e "${required_path}" ]]; then
      printf 'missing required upstream path: %s\n' "${required_path}" >&2
      return 1
    fi
  done

  # 镜像里 WORKDIR /app 的内容装到 /opt/<包名>。cp -a 把同一棵目录树里的硬链接原样保留
  install -dm755 "${app_root}"
  cp -a "${srcdir}/image/app/." "${app_root}/"

  find "${app_root}" -type d -exec chmod 755 '{}' +
  find "${app_root}" -type f -perm /111 -exec chmod 755 '{}' +
  find "${app_root}" -type f ! -perm /111 -exec chmod 644 '{}' +

  # 启动器固定走系统 Node，命令名沿用上游 package.json 里 bin 的名字
  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/${_pkgname}-gateway" <<'SCRIPT'
#!/bin/sh
exec /usr/bin/node /opt/tokedex-bin/dist/cli.js "$@"
SCRIPT

  install -Dm644 "${app_root}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

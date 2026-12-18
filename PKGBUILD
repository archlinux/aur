# Maintainer: Attila Greguss <floyd0122[at]gmail[dot]com>
# armv7h and aarch64 Comaintainers needed

pkgbase=dotnet-core-10.0-bin
pkgname=(
  'aspnet-runtime-10.0-bin'
  'dotnet-runtime-10.0-bin'
  'dotnet-sdk-10.0-bin'
  'dotnet-targeting-pack-10.0-bin'
  'aspnet-targeting-pack-10.0-bin'
 )
pkgver=10.0.16.sdk405
_runtimever=10.0.16
_sdkver=10.0.405
pkgrel=2
arch=('x86_64' 'armv7h' 'aarch64')
url='https://www.microsoft.com/net/core'
license=('MIT')
options=('staticlibs')
source_armv7h=("https://builds.dotnet.microsoft.com/dotnet/Sdk/${_sdkver}/dotnet-sdk-${_sdkver}-linux-arm.tar.gz")
source_aarch64=("https://builds.dotnet.microsoft.com/dotnet/Sdk/${_sdkver}/dotnet-sdk-${_sdkver}-linux-arm64.tar.gz")
source_x86_64=("https://builds.dotnet.microsoft.com/dotnet/Sdk/${_sdkver}/dotnet-sdk-${_sdkver}-linux-x64.tar.gz")
sha512sums_armv7h=('9832bc375df4c395fdb5aa033eaa69fc24b365ffb9435aebf807e466ba60471e762bd3c34d0b3d7d2a67559926aa04c250e6db565fbee77c5920239006fa1a8d')
sha512sums_aarch64=('edd11c67120c01ca567547f5eaf018fbff6dad7f3bf09b2528b81f4e52c99aec931be3a486552578b988937ef3fabf7a097e9d9fdc91473c79503ae3cee8d7bb')
sha512sums_x86_64=('04194d97c08e371b9a91fa0617ad23dc6b228d3f7c776201c01af1433d569f95f3f30c88c6617c3bbc70f54eb8b4c4333a8b02bdb3ec80fb684dce54e2a37da5')

package_dotnet-runtime-10.0-bin() {
  pkgdesc='The .NET Core runtime (binary)'
  depends=(
  	"dotnet-host>=${_runtimever}"
    'libgcc'
    'libstdc++'
    'glibc'
    'icu'
    'krb5'
    'libunwind'
    'zlib'
    'openssl'
  )
  optdepends=('lttng-ust2.12: CoreCLR tracing')
  provides=("dotnet-runtime=${_runtimever%.*}" "dotnet-runtime=${_runtimever}" "dotnet-runtime-10.0")
  conflicts=("dotnet-runtime=${_runtimever}" "dotnet-runtime-10.0")

  install -dm 755 "${pkgdir}"/usr/share/{dotnet/shared,licenses}
  cp -dr --no-preserve='ownership' shared/Microsoft.NETCore.App "${pkgdir}"/usr/share/dotnet/shared/
  ln -s dotnet-host-bin "${pkgdir}"/usr/share/licenses/dotnet-runtime-10.0-bin
}

package_aspnet-runtime-10.0-bin() {
  pkgdesc='The ASP.NET Core runtime (binary)'
  depends=('dotnet-runtime-10.0-bin')
  provides=("aspnet-runtime=${_runtimever%.*}" "aspnet-runtime=${_runtimever}" "aspnet-runtime-10.0")
  conflicts=("aspnet-runtime=${_runtimever}" "aspnet-runtime-10.0")

  install -dm 755 "${pkgdir}"/usr/share/{dotnet/shared,licenses}
  cp -dr --no-preserve='ownership' shared/Microsoft.AspNetCore.App "${pkgdir}"/usr/share/dotnet/shared/
  ln -s dotnet-host-bin "${pkgdir}"/usr/share/licenses/aspnet-runtime-10.0-bin
}

package_dotnet-sdk-10.0-bin() {
  pkgdesc='The .NET Core SDK (binary)'
  depends=(
    'glibc'
    'libgcc'
    'libstdc++'
    'dotnet-runtime-10.0-bin'
    'dotnet-targeting-pack-10.0-bin'
    'netstandard-targeting-pack')
  optdepends=('aspnet-targeting-pack-bin: Build ASP.NET Core applications')
  provides=("dotnet-sdk=${pkgver%.*.sdk*}" "dotnet-sdk=${pkgver}" "dotnet-sdk-10.0")
  conflicts=("dotnet-sdk=${pkgver}" "dotnet-sdk-10.0")

  install -dm 755 "${pkgdir}"/usr/share/{dotnet,licenses}
  cp -dr --no-preserve='ownership' sdk sdk-manifests templates "${pkgdir}"/usr/share/dotnet/
  install -dm 755 "${pkgdir}"/usr/share/dotnet/metadata/workloads/"${_sdkver}"
  touch "${pkgdir}"/usr/share/dotnet/metadata/workloads/"${_sdkver}"/userlocal
  ln -s dotnet-host-bin "${pkgdir}"/usr/share/licenses/dotnet-sdk-10.0-bin
}

package_dotnet-targeting-pack-10.0-bin() {
  pkgdesc='The .NET Core targeting pack (binary)'
  depends=(
    'netstandard-targeting-pack'
  )
  provides=(dotnet-targeting-pack=${_runtimever%.*} dotnet-targeting-pack=${_runtimever} dotnet-targeting-pack-10.0)
  conflicts=(dotnet-targeting-pack=${_runtimever} dotnet-targeting-pack-10.0)

  if [ $CARCH = 'x86_64' ]; then msarch=x64;
  elif [ $CARCH = 'armv7h' ]; then msarch=arm;
  elif [ $CARCH = 'aarch64' ]; then msarch=arm64; fi

  install -dm 755 "${pkgdir}"/usr/share/{dotnet,dotnet/packs,licenses}
  cp -dr --no-preserve='ownership' packs/Microsoft.NETCore.App.{Host.linux-${msarch},Ref} "${pkgdir}"/usr/share/dotnet/packs/
  ln -s dotnet-host-bin "${pkgdir}"/usr/share/licenses/dotnet-targeting-pack-10.0-bin
}

package_aspnet-targeting-pack-10.0-bin() {
  pkgdesc='The ASP.NET Core targeting pack (binary)'
  depends=(
    'dotnet-targeting-pack-10.0-bin'
  )
  provides=(aspnet-targeting-pack=${_runtimever%.*} aspnet-targeting-pack=${_runtimever} aspnet-targeting-pack-10.0)
  conflicts=(aspnet-targeting-pack=${_runtimever} aspnet-targeting-pack-10.0)

  install -dm 755 "${pkgdir}"/usr/share/{dotnet,dotnet/packs,licenses}
  cp -dr --no-preserve='ownership' packs/Microsoft.AspNetCore.App.Ref "${pkgdir}"/usr/share/dotnet/packs/
  ln -s dotnet-host-bin "${pkgdir}"/usr/share/licenses/aspnet-targeting-pack-10.0-bin
}

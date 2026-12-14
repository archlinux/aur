# Maintainer: Eli T. Drumm <eli@eli.td>
# Contributor: Lionel Miller <delonorm@gmail.com>

pkgname=gatk-bin
pkgver=4.7.0.0
pkgrel=1
pkgdesc="Variant discovery in high-throughput bioinformatics sequencing data"
arch=('any')
url="https://gatk.broadinstitute.org/"
license=('Apache-2.0')
depends=('java-runtime>=17' 'python')
optdepends=('r: plot generation for some tools')
provides=("gatk=${pkgver}")
conflicts=('gatk')
source=("https://github.com/broadinstitute/gatk/releases/download/${pkgver}/gatk-${pkgver}.zip"
        _gatk)
sha512sums=('add172bd6d3b70b76c5de6f292b6dd103d4be6fc7b223708c7e371125c252f7e30707f5c10f9c1ef6ed2437c10328c1b8b2a2264d4b2c81f0bb278b3bab5050f'
            'fa730bce2f295c80bc4217a54adf005ffa93ca1d0d0f1e84c6d35efaa5b933d7a49b979117daf716c07b01ddcc50620240988fb96e10a3ca6a5e84e4ac6f1c5b')

prepare() {
  cd "gatk-${pkgver}"

  # The completion script passes its word lists to compgen -W in single
  # quotes and relies on bash expanding them there. zsh's compgen does not,
  # so expand them in the caller instead; bash behaves the same either way.
  sed -E -i \
    -e "s/compgen -W '\\$\{([A-Za-z_]+)\[@\]\}'/compgen -W \"\${\1[*]}\"/" \
    -e "s/compgen -W '\\$\{([A-Za-z_]+)\}'/compgen -W \"\${\1}\"/" \
    gatk-completion.sh
  if grep -q "compgen -W '" gatk-completion.sh; then
    echo "gatk-completion.sh has changed; update the sed above" >&2
    return 1
  fi
}

package() {
  cd "gatk-${pkgver}"
  local _dir="/usr/share/java/${pkgname}"

  # Upstream's launcher sets the htsjdk system properties GATK expects and
  # handles --java-options. It resolves its own real path and uses the
  # gatk*local.jar next to it, so it is installed beside the jar and
  # symlinked into PATH.
  install -Dm755 gatk "${pkgdir}${_dir}/gatk"
  install -Dm644 "gatk-package-${pkgver}-local.jar" -t "${pkgdir}${_dir}/"
  install -d "${pkgdir}/usr/bin"
  ln -s "${_dir}/gatk" "${pkgdir}/usr/bin/gatk"

  # Path of the jar in earlier versions of this package.
  ln -s "gatk-package-${pkgver}-local.jar" "${pkgdir}${_dir}/GenomeAnalysisTK.jar"

  install -Dm644 gatk-completion.sh "${pkgdir}/usr/share/bash-completion/completions/gatk"
  install -Dm644 "${srcdir}/_gatk" "${pkgdir}/usr/share/zsh/site-functions/_gatk"
  install -Dm644 README.md GATKConfig.EXAMPLE.properties -t "${pkgdir}/usr/share/doc/${pkgname}/"

  # Not packaged:
  # 1. the Spark jar (only needed for --spark-runner SPARK or GCS; Spark
  #    tools run in local mode from the local jar)
  # 2. scripts/ (example WDL workflows and Dataproc cluster helpers)
  # 3. support for the Python-based tools (the gCNV tools, NVScoreVariants
  #    and others). They need upstream's conda environment, created from
  #    gatkcondaenv.yml and gatkPythonPackageArchive.zip in the release zip;
  #    neither file is installed. Everything else runs without it.
}

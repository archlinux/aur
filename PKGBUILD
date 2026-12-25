# Maintainer: acxz <akashpatel2008 at yahoo dot com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name2=tracing
_name1=skinny
_name0=mlflow
pkgbase=python-$_name0
pkgname=(python-$_name0-$_name2 python-$_name0-$_name1 python-$_name0)
pkgver=3.19.0
pkgrel=2
arch=('any')
_repo='https://github.com/mlflow/mlflow'
license=('Apache-2.0')
depends=('python')
makedepends=('python-setuptools'
             'python-build'
             'python-installer'
             'git'
             'nodejs'
             'zip')
checkdepends=('python-pytest'
              'python-pytest-asyncio'
              'python-pytest-timeout'
              'python-ipywidgets'
              'python-psutil'
              'python-opentelemetry-exporter-otlp-proto-grpc'
              'python-opentelemetry-exporter-otlp-proto-http'
              'python-litellm'
              'python-anyio'
              'python-cachetools'
              'python-click'
              'python-cloudpickle'
              'python-databricks-sdk'
              'python-fastapi'
              'python-gitpython'
              'python-opentelemetry-api'
              'python-opentelemetry-proto'
              'python-opentelemetry-sdk'
              'python-packaging'
              'python-protobuf'
              'python-pydantic'
              'python-dotenv'
              'python-python-multipart'
              'python-yaml'
              'python-requests'
              'python-sqlparse'
              'python-starlette'
              'python-typing_extensions'
              'uvicorn'
              'python-flask-cors'
              'python-flask'
              'python-aiohttp'
              'python-alembic'
              'python-cryptography'
              'python-docker'
              'python-graphene'
              'gunicorn'
              'python-huey'
              'python-matplotlib'
              'python-numpy'
              'python-pandas'
              'python-pyarrow'
              'python-scikit-learn'
              'python-scipy'
              'python-skops'
              'python-sqlalchemy'
              'uv'
              'miniforge')
source=("$_name0::git+$_repo.git#tag=v$pkgver"
        "git+https://github.com/mlflow/skills.git#commit=e62d2b88750b9675c092fcc5cde0cfa8e19024d7")
sha256sums=('41a68322a6e88e55d4454a9863bf234337b4b3cdfb1a0434752ed0b6d27fe763'
            '0675d60ce4fc11a65a4e5686cc6c2451dcaf574406a4fd4442815076ed4b0d2a')

prepare() {
  cd "$_name0"
  # Remove stale build artifacts
  git clean -dfx
  git submodule init $_name0/assistant/skills
  git config submodule.$_name0/assistant/skills.url "$srcdir"/skills
  git -c protocol.file.allow=always submodule update $_name0/assistant/skills
  # Use the setuptools version shipped by Arch
  sed -i '/^requires = /s/"setuptools[<>=!~][^"]*"/"setuptools"/' pyproject.release.toml libs/$_name1/pyproject.toml libs/$_name2/pyproject.toml tests/resources/$_name0-test-plugin/pyproject.toml
  # python-mlflow-skinny already installs the mlflow command
  sed -i '/^\[project.scripts\]$/,/^$/d' pyproject.release.toml
  # pytest-timeout 2.5 only accepts a number for the timeout option
  sed -i 's/^timeout = "\([0-9]*\)"$/timeout = \1.0/' pyproject.toml
  # Python 3.14 raises PicklingError instead of AttributeError for local objects
  sed -i "s/pytest.raises(AttributeError, match=\"<locals>/pytest.raises(pickle.PicklingError, match=\"<locals>/" tests/tracking/test_client.py
  # miniforge uses conda-forge instead of Anaconda's defaults channel
  sed -i 's/^  - defaults$/  - conda-forge/' tests/resources/example_project/conda.yaml
  # Batches are exported by a thread pool, in any order
  sed -i 's/exporter\._client\.log_spans\.call_args_list\[/sorted(exporter._client.log_spans.call_args_list, key=lambda call: (call[0][0], -len(call[0][1])))[/' tests/tracing/export/test_uc_table_exporter.py
}

build() {
  cd "$_name0"
  python -m build --wheel --no-isolation libs/$_name2
  python -m build --wheel --no-isolation libs/$_name1
  export YARN_ENABLE_TELEMETRY=0
  cd $_name0/server/js
  node yarn/releases/yarn-*.cjs install --immutable
  node yarn/releases/yarn-*.cjs build
  cd "$srcdir"/$_name0
  mv pyproject.toml pyproject.dev.toml
  cp pyproject.release.toml pyproject.toml
  python -m build --wheel --no-isolation
  mv pyproject.dev.toml pyproject.toml
  python -m build --wheel --no-isolation tests/resources/$_name0-test-plugin
  bsdtar -tf libs/$_name1/dist/*.whl | grep "^$_name0/" | zip -qd dist/*.whl -@
  bsdtar -tf libs/$_name2/dist/*.whl | grep "^$_name0/" | zip -qd libs/$_name1/dist/*.whl -@
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --import-mode=importlib
    --deselect tests/tracing/utils/test_otlp.py::test_export_to_otel_collector
    --deselect tests/tracing/utils/test_otlp.py::test_dual_export_to_mlflow_and_otel
    --deselect tests/projects/test_projects_cli.py::test_run_local_with_docker_args
    --deselect tests/projects/test_projects_cli.py::test_run_git_ssh
    --deselect tests/projects/test_projects_cli.py::test_run_git_ssh_from_release_version
  )
  local tests=(
    tests/test_runs.py
    tests/tracking/test_client.py
    tests/tracking/test_tracking.py
    tests/projects/test_projects.py
    tests/deployments/test_cli.py
    tests/deployments/test_deployments.py
    tests/projects/test_projects_cli.py
    tests/utils/test_requirements_utils.py::test_infer_requirements_excludes_mlflow
    tests/utils/test_search_utils.py
    tests/store/tracking/test_file_store.py
    tests/utils/test_doctor.py
    tests/tracing
  )
  cd "$_name0"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer libs/$_name2/dist/*.whl
  test-env/bin/python -m installer libs/$_name1/dist/*.whl
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -m installer tests/resources/$_name0-test-plugin/dist/*.whl
  export MLFLOW_HOME=$PWD MLFLOW_CONDA_HOME=/opt/miniforge MLFLOW_SERVER_ENABLE_JOB_EXECUTION=true MLFLOW_DISABLE_TELEMETRY=true
  PATH="$PWD/test-env/bin:$PATH:/opt/miniforge/bin" PYTHONPATH=$PWD test-env/bin/python -P -m pytest "${pytest_options[@]}" "${tests[@]}"
}

package_python-mlflow-tracing() {
  pkgdesc='MLflow Tracing SDK, a lightweight package to instrument code, models and agents with MLflow Tracing.'
  depends+=('python-cachetools'
            'python-databricks-sdk'
            'python-opentelemetry-api'
            'python-opentelemetry-proto'
            'python-opentelemetry-sdk'
            'python-packaging'
            'python-protobuf'
            'python-pydantic')
  url="$_repo/tree/master/libs/$_name2"
  cd "$_name0"
  python -m installer --destdir="$pkgdir" libs/$_name2/dist/*.whl
}

package_python-mlflow-skinny() {
  pkgdesc='A lightweight MLflow package without SQL storage, server, UI, or data science dependencies.'
  depends+=('python-mlflow-tracing'
            'python-anyio'
            'python-cachetools'
            'python-click'
            'python-cloudpickle'
            'python-databricks-sdk'
            'python-fastapi'
            'python-gitpython'
            'python-opentelemetry-api'
            'python-opentelemetry-proto'
            'python-opentelemetry-sdk'
            'python-packaging'
            'python-protobuf'
            'python-pydantic'
            'python-dotenv'
            'python-python-multipart'
            'python-yaml'
            'python-requests'
            'python-sqlparse'
            'python-starlette'
            'python-typing_extensions'
            'uvicorn')
  optdepends=('python-pyarrow: extras'
              'python-requests-auth-aws-sigv4: extras'
              'python-boto3: extras'
              'python-botocore: extras'
              'python-google-cloud-storage: extras'
              'python-azureml-core: extras'
              'python-pysftp: extras'
              'python-paramiko: extras'
              'python-kubernetes: extras'
              'python-prometheus-flask-exporter: extras'

              'python-pymysql: db'
              'python-psycopg2: db'
              'python-psycopg: db'
              'python-pymssql: db'

              'python-azure-storage-file-datalake: databricks'
              'python-google-cloud-storage: databricks'
              'python-boto3: databricks'
              'python-botocore: databricks'
              'python-databricks-agents: databricks'

              'python-boto3: gateway'
              'python-slowapi: gateway'
              'python-tiktoken: gateway'
              'python-httptools: gateway'
              'python-uvloop: gateway'
              'python-watchfiles: gateway'
              'python-websockets: gateway'

              'python-boto3: genai'
              'python-slowapi: genai'
              'python-tiktoken: genai'
              'python-httptools: genai'
              'python-uvloop: genai'
              'python-watchfiles: genai'
              'python-websockets: genai'

              'python-fastmcp: mcp'

              'python-azure-storage-blob: azure'
              'python-azure-identity: azure'

              'python-mlflow-dbstore: sqlserver'

              'python-aliyunstoreplugin: aliyun-oss'

              'python-mlflow-jfrog-plugin: jfrog'

              'python-kubernetes: kubernetes'

              'python-langchain: langchain'

              'python-flask-wtf: auth')
  url="$_repo/tree/master/libs/$_name1"
  cd "$_name0"
  python -m installer --destdir="$pkgdir" libs/$_name1/dist/*.whl
}

package_python-mlflow() {
  pkgdesc='An open source platform for the complete machine learning lifecycle.'
  depends+=('python-mlflow-skinny'
            'python-mlflow-tracing'
            'python-flask-cors'
            'python-flask'
            'python-aiohttp'
            'python-alembic'
            'python-cryptography'
            'python-docker'
            'python-graphene'
            'gunicorn'
            'python-huey'
            'python-matplotlib'
            'python-numpy'
            'python-pandas'
            'python-pyarrow'
            'python-scikit-learn'
            'python-scipy'
            'python-skops'
            'python-sqlalchemy')
  optdepends=('python-requests-auth-aws-sigv4: extras'
              'python-boto3: extras'
              'python-botocore: extras'
              'python-google-cloud-storage: extras'
              'python-azureml-core: extras'
              'python-pysftp: extras'
              'python-paramiko: extras'
              'python-kubernetes: extras'
              'python-prometheus-flask-exporter: extras'

              'python-pymysql: db'
              'python-psycopg2: db'
              'python-psycopg: db'
              'python-pymssql: db'

              'python-azure-storage-file-datalake: databricks'
              'python-google-cloud-storage: databricks'
              'python-boto3: databricks'
              'python-botocore: databricks'
              'python-databricks-agents: databricks'

              'python-boto3: gateway'
              'python-slowapi: gateway'
              'python-tiktoken: gateway'
              'python-httptools: gateway'
              'python-uvloop: gateway'
              'python-watchfiles: gateway'
              'python-websockets: gateway'

              'python-boto3: genai'
              'python-slowapi: genai'
              'python-tiktoken: genai'
              'python-httptools: genai'
              'python-uvloop: genai'
              'python-watchfiles: genai'
              'python-websockets: genai'

              'python-fastmcp: mcp'

              'python-azure-storage-blob: azure'
              'python-azure-identity: azure'

              'python-mlflow-dbstore: sqlserver'

              'python-aliyunstoreplugin: aliyun-oss'

              'python-mlflow-jfrog-plugin: jfrog'

              'python-kubernetes: kubernetes'

              'python-langchain: langchain'

              'python-flask-wtf: auth')
  url="$_repo"
  cd "$_name0"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

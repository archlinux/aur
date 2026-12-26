# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Aseem Athale <athaleaseem@gmail.com>
# Contributor: devome <evinedeng@hotmail.com>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=qdrant-client
pkgname=python-$_name
pkgver=1.21.0
pkgrel=2
pkgdesc='Client library for the Qdrant vector search engine'
arch=('any')
url="https://github.com/qdrant/$_name"
license=('Apache-2.0')
depends=('python'
         'python-httpx'
         'python-h2'
         'python-certifi'
         'python-numpy'
         'python-pydantic'
         'python-grpcio'
         'python-protobuf'
         'python-urllib3')
makedepends=('python-poetry-core'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-asyncio')
optdepends=('python-fastembed: fastembed'

            'python-fastembed-gpu: fastembed-gpu')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('543195c806ec325c3efd13054b0911369f0d5a7ae69e8bb86d6261901ea25f97')

prepare() {
  cd "$_name-$pkgver"
  # Use the poetry-core version shipped by Arch
  sed -i '/^requires = /s/"poetry-core[<>=!~][^"]*"/"poetry-core"/' pyproject.toml
  # Use fcntl from the standard library instead of portalocker, which calls the same flock
  sed -i -e 's/import portalocker\b/import fcntl/' -e 's/portalocker\.unlock(self\._flock_file)/fcntl.flock(self._flock_file, fcntl.LOCK_UN)/' -e 's/portalocker\.lock(/fcntl.flock(/' -e 's/portalocker\.LockFlags\.EXCLUSIVE | portalocker\.LockFlags\.NON_BLOCKING/fcntl.LOCK_EX | fcntl.LOCK_NB/' -e 's/portalocker\.exceptions\.LockException/OSError/' qdrant_client/local/qdrant_local.py qdrant_client/local/async_qdrant_local.py
  # Remove portalocker from the package's metadata, as it is no longer used
  sed -i '/^portalocker = /d' pyproject.toml
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    -k 'not remote_client'
    --ignore=tests/benches
    --ignore=tests/congruence_tests
    --deselect tests/embed_tests/test_local_inference.py::test_upload
    --deselect tests/embed_tests/test_local_inference.py::test_bm25_core
    --deselect 'tests/test_async_qdrant_client.py::test_async_qdrant_client['
    --deselect tests/test_async_qdrant_client.py::test_async_auth
    --deselect tests/test_async_qdrant_client.py::test_auth_token_provider_upload
    --deselect tests/test_async_qdrant_client.py::test_custom_sharding
    --deselect tests/test_migrate.py::test_vector_params
    --deselect tests/test_migrate.py::test_migrate_storage_params
    --deselect tests/test_migrate.py::test_recreate_collection
    --deselect tests/test_qdrant_client.py::test_point_upload
    --deselect tests/test_qdrant_client.py::test_upload_collection
    --deselect tests/test_qdrant_client.py::test_multiple_vectors
    --deselect 'tests/test_qdrant_client.py::test_qdrant_client_integration[False'
    --deselect tests/test_qdrant_client.py::test_qdrant_client_integration_update_collection
    --deselect tests/test_qdrant_client.py::test_points_crud
    --deselect tests/test_qdrant_client.py::test_url_reserved_chars_in_names
    --deselect tests/test_qdrant_client.py::test_quantization_config
    --deselect tests/test_qdrant_client.py::test_custom_sharding
    --deselect tests/test_qdrant_client.py::test_shard_key_from_points_selector
    --deselect tests/test_qdrant_client.py::test_sparse_vectors
    --deselect tests/test_qdrant_client.py::test_vector_update
    --deselect tests/test_qdrant_client.py::test_conditional_payload_update
    --deselect tests/test_qdrant_client.py::test_empty_vector
    --deselect tests/test_qdrant_client.py::test_client_close
    --deselect tests/test_qdrant_client.py::test_timeout_propagation
    --deselect tests/test_qdrant_client.py::test_grpc_compression
    --deselect tests/test_qdrant_client.py::test_auth_token_provider
    --deselect tests/test_qdrant_client.py::test_read_consistency
    --deselect tests/test_qdrant_client.py::test_create_payload_index
    --deselect tests/test_qdrant_client.py::test_strict_mode
    --deselect tests/test_qdrant_client.py::test_upsert_hits_large_request_limit
    --deselect tests/test_qdrant_client.py::test_upsert_hits_write_rate_limit
    --deselect tests/test_qdrant_client.py::test_query_hits_read_rate_limit
    --deselect tests/test_qdrant_client.py::test_cluster_collection_update
    --deselect tests/test_qdrant_client.py::test_cluster_methods
    --deselect tests/test_qdrant_client.py::test_create_text_payload_index_without_tokenizer
    --deselect tests/test_qdrant_client.py::test_memory_placement
    --deselect tests/test_qdrant_client.py::test_id_tracker_memory_placement
    --deselect tests/test_qdrant_client.py::test_rescoring_strategy
    --deselect tests/test_qdrant_client.py::test_require_tenant_filter
    --deselect tests/test_qdrant_client.py::test_max_sparse_dims
    --deselect tests/test_qdrant_client.py::test_keyword_index_prefix
    --deselect tests/test_qdrant_client.py::test_get_optimizations
  )
  cd "$_name-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  test-env/bin/python -P -m pytest "${pytest_options[@]}" qdrant_client tests
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

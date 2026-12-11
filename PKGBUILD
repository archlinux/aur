# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-lerobot
_pkgname=lerobot
pkgver=0.7.1
pkgrel=1
_commit=059f344f98de95cbe221819b7d62683f9a4a43c6
_source="lerobot-$pkgver"
pkgdesc="State-of-the-art machine learning for real-world robotics"
arch=('any')
url="https://github.com/huggingface/lerobot"
license=('Apache-2.0')
depends=(
    'cmake>=3.29.0.1'
    'python>=3.12'
    'python-draccus>=0.11.6'
    'python-einops>=0.8.0'
    'python-gymnasium>=1.1.1'
    'python-huggingface-hub'
    # Full unchanged sidecar locking cases pass with Arch Filelock 4.0.10.
    'python-filelock>=4.0.10'
    'python-filelock<5.0.0'
    'python-fsspec>=2023.5.0'
    'python-numpy>=2.0.0'
    'python-opencv>=4.10.0.84'
    'python-packaging>=24.2'
    'python-pillow>=10.0.0'
    'python-pytorch>=2.7'
    'python-requests>=2.32.5'
    'python-safetensors>=0.4.3'
    'python-setuptools>=71.0.0'
    'python-termcolor>=2.4.0'
    'python-torchvision'
    'python-tqdm>=4.66.0'
    'python-yaml'
)
# CUDA variants provide the shared capability without a version. Keep the
# upstream minimum by rejecting older concrete providers, including VCS builds.
conflicts=(
    'python-torchvision<0.22.0'
    'python-torchvision-cuda<0.22.0'
    'python-torchvision-cuda12.9<0.22.0'
    'python-torchvision-git<0.22.0'
)
makedepends=(
    'git'
    'python-build'
    'python-installer'
    'python-wheel'
)
checkdepends=(
    # The dataset extra exercises LeRobotDataset recording, video encoding,
    # decoding and streaming. Arch's newer PyAV is checked by these tests.
    'python-av'
    'python-datasets'
    'python-httpx'
    'python-jsonlines'
    'python-pandas'
    'python-pyarrow'
    'python-pytest'
    'python-pytest-timeout'
    'python-torchcodec'
)
# Optional integrations retain upstream's own compatibility requirements.
# The package check below exercises the core CPU data-processing interfaces.
optdepends=(
    'ffmpeg: video encoding and dataset conversion'
    'python-accelerate: distributed policy training'
    'python-av: dataset video decoding'
    'python-can: Damiao and RobStride motor buses'
    'python-datasets: Hugging Face dataset integration'
    'python-deepdiff: dataset metadata comparisons'
    'python-diffusers: diffusion, Groot, and multi-task policies'
    'python-grpcio: asynchronous inference'
    'python-hidapi: gamepad teleoperation'
    'python-httpx: remote Hugging Face training jobs'
    'python-imageio: simulation video output'
    'python-jsonlines: dataset JSON Lines support'
    'python-matplotlib: plots and asynchronous inference visualization'
    'python-num2words: SmolVLA policy'
    'python-onnx: Unitree G1 model interchange'
    'python-onnxruntime: Unitree G1 inference'
    'python-openai: annotation pipeline'
    'python-pandas: dataset and annotation processing'
    'python-peft: parameter-efficient policy fine-tuning'
    'python-protobuf: asynchronous inference protocol'
    'python-pyarrow: dataset storage'
    'python-pygame: gamepad and HopeJR teleoperation'
    'python-pynput: keyboard teleoperation'
    'python-pydantic: SARM reward model configuration'
    'python-pyserial: serial hardware controllers'
    'python-pytest: docstring example runner (lerobot.utils.doctest_utils)'
    'python-pyzmq: LeKiwi, Unitree, and asynchronous transport'
    'python-scipy: scientific policy and simulation routines'
    'python-timm: Groot vision models'
    'python-torchcodec: TorchCodec dataset video decoding'
    'python-torchdiffeq: WallX policy'
    'python-transformers: transformer-based policies and tokenizers'
    'python-wandb: experiment tracking during training'
)
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
    'arch-rolling-dependencies.patch'
    'hub-runtime-version.patch'
    'check-hub-runtime.py'
    'filelock-tested-floor.patch'
    'pyav-codec-options.patch'
    'docker-source-checkout-fixture.patch'
)
sha256sums=(
    '38260bcaa30078a73ef690f960a79269a3f07b57c803a73c4e1ded5b3234ceb8'
    '3c639bc7a696ad8270ce6a053a24864be492ff4edc8b7784171638a6aaba5781'
    'e795611328905d411f018e496141b990b01bb7f016e03e84a21bf4f031552b7f'
    'c201a04001ef9965dac6fdf8e796d3555fa0eea16dca89bf47462743f8e7ac79'
    '58c20a8d46e6c5fade47cf442844c969b7fd3cf43fef9ff493e6f104171fc540'
    '3534f13365494964395366f90d5579e5183327e02e2768c3cab27a9105a94499'
    '939f7611416ba62376bda7f5b93e8619c30eb9991a13f37dff748c67b925fa69'
)

# Declare the checked Git LFS objects separately from the tag archive.
_test_fixtures=(
    '9dc9df05797dc0e7b92edc845caab2e4c37c3cfcabb4ee6339c67212b5baba3b tests/artifacts/cameras/image_128x128.png'
    '7e11af87616b83c1cdb30330e951b91e86b51c64a1326e1ba5b4a3fbcdec1a11 tests/artifacts/cameras/image_160x120.png'
    'b8840fb643afe903191248703b1f95a57faf5812ecd9978ac502ee939646fdb2 tests/artifacts/cameras/image_320x180.png'
    'f79d14daafb1c0cf2fec5d46ee8029a73fe357402fdd31a7cd4a4794d7319a7c tests/artifacts/cameras/image_480x270.png'
    'a8d6e64d6cb0e02c94ae125630ee758055bd2e695772c0463a30d63ddc6c5e17 tests/artifacts/cameras/test_rs.bag'
    '6bdf22208d49cd36d24bc844d4d8bda5e321eafe39d2b470e4fc95c7812fdb24 tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_0.safetensors'
    '8920d5ebab36ffcba9aa74dcd91677c121f504b4d945b472352d379f9272fabf tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_1.safetensors'
    '35723f2db499da3d9d121aa79d2ff4c748effd7c2ea92f277ec543a82fb843ca tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_250.safetensors'
    '53172b773d4a78bb3140f10280105c2c4ebcb467f3097579988d42cb87790ab9 tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_251.safetensors'
    '58a5d91573e7dd2352a1454a5c9118c9ad3798428a0104e5e0b57fc01f780ae7 tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_498.safetensors'
    'bb65a25e989a32a8b6258d368bd077e4548379c74ab5ada01cc532d658670df0 tests/artifacts/datasets/lerobot/aloha_sim_insertion_human/frame_499.safetensors'
    'c3dcff0a705ebfdaf11b7f49ad85b464eff03477ace3d63ce45d6a3a10b429d5 tests/artifacts/datasets/lerobot/pusht/frame_0.safetensors'
    'd8ab0274761cdd758bafdf274ce3e6398cd6f0df23393971f3e1b6b465d66ef3 tests/artifacts/datasets/lerobot/pusht/frame_1.safetensors'
    'aee60956925da9687546aafa770d5e6a04f99576f903b08d0bd5f8003a7f4f3e tests/artifacts/datasets/lerobot/pusht/frame_159.safetensors'
    'c8d9f9cc9e232820760fe4a46b47000c921fa5d868420e55d8dbc05dae56e8bd tests/artifacts/datasets/lerobot/pusht/frame_160.safetensors'
    '01cfe50c537e3aef0cd5947ec0b15b321b54ecb461baf7b4f2506897158eebc8 tests/artifacts/datasets/lerobot/pusht/frame_80.safetensors'
    '96431ca3479eef2379406ef901cad7ba5eac4f7edcc48ecc9e8d1fa0e99d8017 tests/artifacts/datasets/lerobot/pusht/frame_81.safetensors'
    '3763d7bff7873cb40ea9d6f2f98d45fcf163addcd2809b6c59f273b6c3627ad5 tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_0.safetensors'
    '24150994c6959631dc081b43e4001a8664e13b194ac194a32100f7d3fd2c0d0f tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_1.safetensors'
    'c9c3fdf34debe47d4b80570a19e676185449df749f37daa2111184c1f439ae5f tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_12.safetensors'
    'f8cfbe444c14d643da2faea9f6a402ddb37114ab15395c381f1a7982e541f868 tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_13.safetensors'
    '07c5c1a63998884ee747a6d0aa8f49217da3c32af2760dad2a9da794d3517003 tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_23.safetensors'
    '9927ec508e3335f8b10cf3682e41dedb7e647f92a2063a4196f1e48749c47bc5 tests/artifacts/datasets/lerobot/xarm_lift_medium/frame_24.safetensors'
    '2191cd86e9e32ecbe18e33ad68d49060e479723ab5a3212bbb26df3025ccb568 tests/artifacts/encoded_videos/clip_32x48.mp4'
    '3e0ebf563ba3ed9c24b691a0f0b29e0294a1fa9b51422e1ece296155f1465768 tests/artifacts/encoded_videos/clip_4frames.mp4'
    '8475bfd5e6c4c780df46200e2b027e262b38436c57d01078bd943a5b87c65b8f tests/artifacts/encoded_videos/clip_5frames.mp4'
    '6434322d1c671a7d132367619f841a775317cb9ff973f3f4505831e3ed74076d tests/artifacts/encoded_videos/clip_6frames.mp4'
    '8efc84375e92a3499cef93100e04d8fb354670f3d9e0db2097b52575927284fc tests/artifacts/encoded_videos/clip_h264.mp4'
    '5e67e2d1041feea0640e1bb2a4fcfaf775209c1529979836e8e2154cfd519c15 tests/artifacts/encoded_videos/open_gop_h264.mp4'
    '53611b43cd3605dca6c01511fe88d094fcef55d8e94e47b20396b115c6dc2195 tests/artifacts/image_transforms/default_transforms.safetensors'
    '9d4ebab73eabddc58879a4e770289d19e00a1a4cf2fa5fa33cd3a3246992bc90 tests/artifacts/image_transforms/single_transforms.safetensors'
    'ee0c29d3782aa1cadcf4dc6ed767d9460ff00fff9fc70b460502340b832eefcc tests/artifacts/policies/aloha_sim_insertion_human_act_/actions.safetensors'
    '1a7a8b1a457149109f843c32bcbb047d09de2201847b9b79f7501b447f77ecf4 tests/artifacts/policies/aloha_sim_insertion_human_act_/grad_stats.safetensors'
    '5e6ce85296b2009e7c2060d336c0429b1c7197d9adb159e7df0ba18003067b36 tests/artifacts/policies/aloha_sim_insertion_human_act_/output_dict.safetensors'
    'ea76e6711959fd3f905ec2bdc306f488920f00ec99421e4870d05f6205eb323e tests/artifacts/policies/aloha_sim_insertion_human_act_/param_stats.safetensors'
    '51effd76b73e972f10d31f5084ab906386134b600c87b2668767d30232a902bd tests/artifacts/policies/pusht_diffusion_/actions.safetensors'
    'd4d7a16ca67f9adefac0e0620a7b2e9c822f2db42faaaced7a89fbad60e5ead4 tests/artifacts/policies/pusht_diffusion_/grad_stats.safetensors'
    '796c439ee8a64bf9901ff8325e7419bda8bd316360ee95e6304e8e1ae0f4c36c tests/artifacts/policies/pusht_diffusion_/output_dict.safetensors'
    'ad33a8b47c39c2e1374567ff9da43cdb95e2dbe904c1b02a35051346d3043095 tests/artifacts/policies/pusht_diffusion_/param_stats.safetensors'
    'd640988f2269cf6aa03c8ee17f9d096edace83d837f90025011fafec5bf53c61 tests/artifacts/policies/xarm_lift_medium_tdmpc_use_mpc/actions.safetensors'
    '32ddf36af25791935b395c7641531cda14d5c4a2cf654a2e76ac45271665d07a tests/artifacts/policies/xarm_lift_medium_tdmpc_use_mpc/grad_stats.safetensors'
    '22a1031a2acfc36a455bff73ffbe097cfeb7742b6485e7422507e78d7a682703 tests/artifacts/policies/xarm_lift_medium_tdmpc_use_mpc/output_dict.safetensors'
    'b5dca7940998421ae58e9e26b2b2641b058d23b0270b7a147ebf85fbbdce7184 tests/artifacts/policies/xarm_lift_medium_tdmpc_use_mpc/param_stats.safetensors'
    '2212ae7b910d14d723214f5af50985e419f7bd0f4261565ef48b1ef495443d6d tests/artifacts/policies/xarm_lift_medium_tdmpc_use_policy/actions.safetensors'
    '32ddf36af25791935b395c7641531cda14d5c4a2cf654a2e76ac45271665d07a tests/artifacts/policies/xarm_lift_medium_tdmpc_use_policy/grad_stats.safetensors'
    '22a1031a2acfc36a455bff73ffbe097cfeb7742b6485e7422507e78d7a682703 tests/artifacts/policies/xarm_lift_medium_tdmpc_use_policy/output_dict.safetensors'
    'b5dca7940998421ae58e9e26b2b2641b058d23b0270b7a147ebf85fbbdce7184 tests/artifacts/policies/xarm_lift_medium_tdmpc_use_policy/param_stats.safetensors'
)
declare -A _fixture_seen=()
while IFS=' ' read -r _fixture_sha _fixture_path; do
    [[ ${_fixture_seen[$_fixture_sha]+present} ]] && continue
    _fixture_seen[$_fixture_sha]=1
    _fixture_name="lerobot-fixture-${_fixture_sha}.lfs"
    source+=("$_fixture_name::https://media.githubusercontent.com/media/huggingface/lerobot/$_commit/$_fixture_path")
    sha256sums+=("$_fixture_sha")
    noextract+=("$_fixture_name")
done < <(printf '%s\n' "${_test_fixtures[@]}")
unset _fixture_seen _fixture_sha _fixture_path _fixture_name

prepare() {
    cd "$_source"

    local fixture_sha fixture_path
    while IFS=' ' read -r fixture_sha fixture_path; do
        grep -Fxq "oid sha256:$fixture_sha" "$fixture_path"
        cp -- "$srcdir/lerobot-fixture-${fixture_sha}.lfs" "$fixture_path"
    done < <(printf '%s\n' "${_test_fixtures[@]}")

    # Arch moves faster than the conservative upstream dependency matrix.
    # Keep every still-valid cap and relax only versions covered by check().
    git apply --check ../arch-rolling-dependencies.patch
    git apply --whitespace=nowarn ../arch-rolling-dependencies.patch
    git apply --check ../filelock-tested-floor.patch
    git apply --whitespace=nowarn ../filelock-tested-floor.patch
    git apply --check ../hub-runtime-version.patch
    git apply --whitespace=nowarn ../hub-runtime-version.patch
    # PyAV 16 removed Codec.descriptor. Read codec-private options from a
    # codec context with Arch's PyAV, keeping the older interface working.
    git apply --check ../pyav-codec-options.patch
    git apply --whitespace=nowarn ../pyav-codec-options.patch
    git apply --whitespace=nowarn "../docker-source-checkout-fixture.patch"
    # Upstream includes the Draccus choice-discriminator fix.
}

build() {
    cd "$_source"
    rm -rf build dist
    python -m build --wheel --no-isolation
}

check() {
    cd "$_source"

    local site_packages
    site_packages="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"

    rm -rf "$srcdir/lerobot-check" "$srcdir/lerobot-test-suite" \
        "$srcdir/lerobot-hf-home" "$srcdir/lerobot-pytest-tmp"
    python -m installer --destdir="$srcdir/lerobot-check" dist/*.whl
    mkdir -p "$srcdir/lerobot-test-suite"
    # Upstream tests read repository files beside tests/: CI scripts,
    # examples, Docker simulator configurations, benchmark definitions,
    # pyproject.toml and source modules loaded by path. Copy the complete
    # checked-out tree without Git metadata or build outputs. The src layout
    # is not importable from there, so lerobot still resolves to the wheel.
    tar -C "$srcdir/$_source" --exclude=./.git --exclude=./build \
        --exclude=./dist -cf - . | tar -C "$srcdir/lerobot-test-suite" -xf -

    cd "$srcdir/lerobot-test-suite"
    PYTHONPATH="$srcdir/lerobot-check$site_packages" \
        python "$srcdir/check-hub-runtime.py" "$srcdir/lerobot-check$site_packages"
    # Network: these cases download environments, datasets or checkpoints
    # from the Hugging Face Hub. All local environment, dataset and policy
    # tests still run, including recording, encoding and decoding videos.
    local -a hub_cases=(
        'tests/envs/test_envs.py::test_make_env_from_hub_with_trust[lerobot/cartpole-env]'
        'tests/envs/test_envs.py::test_make_env_from_hub_with_trust[lerobot/cartpole-env@main]'
        'tests/envs/test_envs.py::test_make_env_from_hub_with_trust[lerobot/cartpole-env:env.py]'
        'tests/envs/test_envs.py::test_make_env_from_hub_async'
        'tests/datasets/test_dataset_tools.py::test_convert_image_to_video_dataset'
        'tests/datasets/test_dataset_tools.py::test_convert_image_to_video_dataset_subset_episodes'
        'tests/datasets/test_datasets.py::test_factory[aloha-lerobot/aloha_sim_insertion_human-act]'
        'tests/datasets/test_datasets.py::test_factory[aloha-lerobot/aloha_sim_insertion_human_image-act]'
        'tests/datasets/test_datasets.py::test_factory[pusht-lerobot/pusht-diffusion]'
        'tests/datasets/test_datasets.py::test_factory[pusht-lerobot/pusht_image-vqbet]'
        'tests/datasets/test_datasets.py::test_backward_compatibility[lerobot/pusht]'
        'tests/datasets/test_datasets.py::test_backward_compatibility[lerobot/aloha_sim_insertion_human]'
        'tests/datasets/test_datasets.py::test_backward_compatibility[lerobot/xarm_lift_medium]'
        'tests/policies/test_policies.py::test_act_backbone_lr'
        'tests/policies/test_policies.py::test_backward_compatibility[lerobot/aloha_sim_insertion_human-act-policy_kwargs1-]'
        'tests/policies/test_relative_actions.py::test_roundtrip_3d'
        'tests/policies/test_relative_actions.py::test_roundtrip_2d'
        'tests/policies/test_relative_actions.py::test_stacked_state_anchors_on_the_current_frame'
        'tests/policies/test_relative_actions.py::test_no_mutation'
        'tests/policies/test_relative_actions.py::test_chunk_stats_have_larger_std_than_frame_stats'
        'tests/policies/test_relative_actions.py::test_full_pipeline_roundtrip'
        'tests/policies/test_relative_actions.py::test_normalized_relative_values_are_reasonable'
        'tests/policies/test_relative_actions.py::test_processor_step_roundtrip'
        'tests/policies/test_relative_actions.py::test_processor_step_disabled_is_noop'
        'tests/policies/test_relative_actions.py::test_relative_with_action_chunks'
        'tests/policies/test_relative_actions.py::test_relative_stats_match_actual_data_distribution'
        'tests/policies/test_relative_actions.py::test_quantile_normalization_roundtrip'
        'tests/policies/test_relative_actions.py::test_state_not_modified_by_relative_processor'
    )
    # Hardware encoders: Arch's FFmpeg provides the VA-API and QSV encoders,
    # which accept only hardware frames. These option tests assume the
    # encoders are absent (PyAV wheels) and use the software yuv420p default.
    # No VA-API or QSV device exists in the build environment.
    local -a hardware_cases=(
        'tests/datasets/test_video_encoding.py::TestCodecOptions::test_vaapi_options'
        'tests/datasets/test_video_encoding.py::TestCodecOptions::test_qsv_options'
    )
    # Docker simulator launch builds images from a source checkout. The
    # installed package reports that by design, so these need the source layout.
    local -a checkout_cases=(
        'tests/scripts/test_lerobot_env_server.py::test_docker_launch_selects_backend_from_overridden_config'
        'tests/scripts/test_lerobot_env_server.py::test_docker_launch_serves_an_envhub_repository'
        'tests/scripts/test_lerobot_env_server.py::test_docker_launch_builds_a_local_envhub_directory'
    )
    local -a deselect=()
    local node
    for node in "${hub_cases[@]}" "${hardware_cases[@]}" "${checkout_cases[@]}"; do
        deselect+=("--deselect=$node")
    done
    CUDA_VISIBLE_DEVICES='' \
    HF_HOME="$srcdir/lerobot-hf-home" \
    HF_HUB_OFFLINE=1 \
    LEROBOT_TEST_DEVICE='cpu' \
    PYTHONPATH="$srcdir/lerobot-check$site_packages" \
        python -m pytest tests -vv -rfEs --maxfail=10 --timeout=300 \
            --basetemp="$srcdir/lerobot-pytest-tmp" "${deselect[@]}"
}

package() {
    cd "$_source"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

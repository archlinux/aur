export CUDA_PATH=/opt/cuda
export PATH=$PATH:/opt/cuda/bin:/opt/cuda/integration/nsight-compute:/opt/cuda/integration/nsight-systems

# Host compiler for nvcc: CUDA 13.0 supports up to GCC 15
export NVCC_CCBIN=/usr/bin/g++-15

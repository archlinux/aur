#!/usr/bin/env python3

import sys

import jax.numpy as jnp
import mpi4jax
from mpi4py import MPI

variant = sys.argv[1]
assert mpi4jax.has_cuda_support() == (variant == "cuda")
assert mpi4jax.has_sycl_support() == (variant == "sycl")
assert mpi4jax.allreduce(jnp.array(1), op=MPI.SUM) == MPI.COMM_WORLD.size

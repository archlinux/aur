"""Smoke test for tflite_runtime, run by check() in the PKGBUILD.

Runs a few of the test models shipped in tensorflow/lite/testdata and checks
their outputs. Usage: test_tflite_runtime.py TESTDATA_DIR
"""

import sys
from pathlib import Path

import numpy as np
from tflite_runtime.interpreter import Interpreter


def run(model, inputs):
    """Run the model with each input filled with a constant, by input name."""
    interpreter = Interpreter(model_path=str(model))
    interpreter.allocate_tensors()
    for detail in interpreter.get_input_details():
        value = np.full(detail["shape"], inputs[detail["name"]], detail["dtype"])
        interpreter.set_tensor(detail["index"], value)
    interpreter.invoke()
    return {
        detail["name"]: interpreter.get_tensor(detail["index"])
        for detail in interpreter.get_output_details()
    }


def check(model, inputs, expected):
    outputs = run(model, inputs)
    for name, value in expected.items():
        assert np.allclose(outputs[name], value), (model.name, name, outputs[name])
    print(f"{model.name}: ok")


def main():
    testdata = Path(sys.argv[1])
    # output = (input + input) + input
    check(testdata / "add.bin", {"input": 1.5}, {"output": 4.5})
    # Same graph, uint8 with scale 1/255 and zero point 0
    check(testdata / "add_quantized.bin", {"input": 50}, {"output": 150})
    # x = a + b + c, y = b + c + d
    check(
        testdata / "multi_add.bin",
        {"a": 1, "b": 10, "c": 100, "d": 1000},
        {"x": 111, "y": 1110},
    )


if __name__ == "__main__":
    main()

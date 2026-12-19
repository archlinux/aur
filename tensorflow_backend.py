"""Use Arch's TensorFlow Lite interpreter behind the upstream buffer interface.

The original ctypes backend remains available when callers supply a library path.
"""
import ctypes
from functools import wraps, lru_cache
from types import BuiltinFunctionType
from threading import RLock
from types import SimpleNamespace
import numpy as np

_import_lock = RLock()


@lru_cache(maxsize=1)
def _interpreter_class():
    # TensorFlow 2.22 attaches export metadata to numpy.issubdtype.
    # NumPy 2.6 implements it as a built-in without a writable __dict__.
    with _import_lock:
        original = np.issubdtype
        if not isinstance(original, BuiltinFunctionType):
            from tensorflow.lite.python.interpreter import Interpreter
            return Interpreter

        @wraps(original)
        def issubdtype(*args, **kwargs):
            return original(*args, **kwargs)

        np.issubdtype = issubdtype
        try:
            from tensorflow.lite.python.interpreter import Interpreter
            return Interpreter
        finally:
            if np.issubdtype is issubdtype:
                np.issubdtype = original


def _value(value):
    return value.value if hasattr(value, 'value') else value

class TensorFlowBackend:
    def TfLiteModelCreateFromFile(self, path):
        return path.decode('utf-8') if isinstance(path, bytes) else str(path)

    def TfLiteInterpreterCreate(self, model, options):
        Interpreter = _interpreter_class()
        return SimpleNamespace(interpreter=Interpreter(model_path=model, num_threads=1))

    def TfLiteInterpreterAllocateTensors(self, handle):
        handle.interpreter.allocate_tensors()
        return 0

    def TfLiteInterpreterInvoke(self, handle):
        handle.interpreter.invoke()
        return 0

    def TfLiteInterpreterGetInputTensor(self, handle, index):
        return (handle, True, int(_value(index)))

    def TfLiteInterpreterGetOutputTensor(self, handle, index):
        return (handle, False, int(_value(index)))

    @staticmethod
    def _details(tensor):
        handle, is_input, index = tensor
        details = handle.interpreter.get_input_details() if is_input else handle.interpreter.get_output_details()
        return details[index]

    def TfLiteTensorByteSize(self, tensor):
        detail = self._details(tensor)
        return int(np.prod(detail['shape'])) * np.dtype(detail['dtype']).itemsize

    def TfLiteTensorNumDims(self, tensor):
        return len(self._details(tensor)['shape'])

    def TfLiteTensorDim(self, tensor, index):
        return int(self._details(tensor)['shape'][int(_value(index))])

    def TfLiteTensorType(self, tensor):
        types = {np.dtype(np.float32): 1, np.dtype(np.int32): 2,
                 np.dtype(np.uint8): 3, np.dtype(np.int64): 4,
                 np.dtype(np.bool_): 6, np.dtype(np.int16): 7,
                 np.dtype(np.int8): 9, np.dtype(np.float64): 11}
        return types[np.dtype(self._details(tensor)['dtype'])]

    def TfLiteTensorQuantizationParams(self, tensor):
        scale, zero_point = self._details(tensor)['quantization']
        return SimpleNamespace(scale=scale, zero_point=zero_point)

    def TfLiteInterpreterResizeInputTensor(self, handle, index, dimensions, count):
        detail=handle.interpreter.get_input_details()[int(_value(index))]
        shape=[int(dimensions[i]) for i in range(int(_value(count)))]
        handle.interpreter.resize_tensor_input(detail['index'], shape)
        return 0

    def TfLiteTensorCopyFromBuffer(self, tensor, pointer, size):
        detail=self._details(tensor)
        if int(_value(size)) != self.TfLiteTensorByteSize(tensor):
            raise ValueError('Input tensor byte count does not match its shape')
        data=np.frombuffer(ctypes.string_at(pointer, int(_value(size))), dtype=detail['dtype']).reshape(detail['shape'])
        tensor[0].interpreter.set_tensor(detail['index'], data)
        return 0

    def TfLiteTensorCopyToBuffer(self, tensor, pointer, size):
        detail=self._details(tensor)
        data=tensor[0].interpreter.get_tensor(detail['index'])
        if int(_value(size)) != data.nbytes:
            raise ValueError('Output tensor byte count does not match its shape')
        ctypes.memmove(pointer, data.ctypes.data, data.nbytes)
        return 0

    def TfLiteInterpreterDelete(self, handle):
        handle.interpreter=None

    def TfLiteModelDelete(self, model):
        pass

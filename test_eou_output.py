from types import SimpleNamespace

from nemo.collections.asr.inference.pipelines.base_pipeline import TranscribeStepOutput
from nemo.collections.asr.inference.streaming.state import state as state_module
from nemo.collections.asr.inference.streaming.state.state import StreamingState


def test_empty_eou_is_exposed():
    state = StreamingState()
    state.update_state({"tokens": []}, eou_detected=True)
    output = TranscribeStepOutput.from_state(
        state, SimpleNamespace(stream_id=1, is_first=True))
    assert output.is_final is True
    assert output.final_transcript == ""


def test_nonempty_update_uses_previous_eou_for_overlap(monkeypatch):
    state = StreamingState()
    state.eou_detected_before = True
    state.last_token = 2
    state.last_token_idx = 1
    overlaps = []
    state._update_state = lambda _output, overlap: overlaps.append(overlap)
    monkeypatch.setattr(
        state_module, "detect_overlap",
        lambda **_kwargs: (_ for _ in ()).throw(AssertionError("wrong overlap branch")))
    state.update_state(
        {"tokens": [2], "timesteps": [1], "confidences": []},
        eou_detected=False)
    assert overlaps == [1]
    assert state.eou_detected_before is False

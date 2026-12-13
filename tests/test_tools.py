import sys; sys.path.insert(0,"tools")
from subtitle_timing_checker import parse_srt, check
from prompt_compressor import compress
def test_srt_ok():
    cues=parse_srt("1\n00:00:00,000 --> 00:00:02,000\nHello world\n")
    assert len(cues)==1 and check(cues)==[]
def test_srt_overlap():
    cues=parse_srt("1\n00:00:00,000 --> 00:00:02,000\nHello\n\n2\n00:00:01,000 --> 00:00:03,000\nWorld\n")
    assert any("overlap" in i for i in check(cues))
def test_compress_keeps_identity():
    out=compress("Same face and same hair. "+"Filler sentence here. "*100, limit=200)
    assert len(out)<=200 and "Same face" in out

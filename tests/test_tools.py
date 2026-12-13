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
import os, tempfile
from rename_series import plan_renames, apply_plan
def test_rename_series():
    with tempfile.TemporaryDirectory() as d:
        for n in ["b.mp4","a.mp4","note.txt"]:
            open(os.path.join(d,n),"w").close()
        plan=plan_renames(d,"book","mp4",start=7,pad=2)
        assert [os.path.basename(n) for _,n in plan]==["book07.mp4","book08.mp4"]
        assert apply_plan(plan)==2
        assert sorted(os.listdir(d))==["book07.mp4","book08.mp4","note.txt"]
from check_links import extract_links, check_links
def test_check_links_ok():
    links=extract_links("[a](https://linktr.ee/akitreads) and https://github.com/Josewuuuu/cantonese-ai-creator-kit.")
    assert links==["https://linktr.ee/akitreads","https://github.com/Josewuuuu/cantonese-ai-creator-kit"]
    issues,_=check_links(links); assert issues==[]
def test_check_links_placeholder():
    issues,_=check_links(["https://example.com/x","https://nodot/path"])
    assert any("placeholder" in i for i in issues) and any("bad host" in i for i in issues)

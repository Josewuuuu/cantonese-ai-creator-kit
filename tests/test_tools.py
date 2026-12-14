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
from make_contact_sheet import collect_images, grid_layout, sheet_size, make_sheet
def test_contact_sheet_layout():
    assert grid_layout(0, 5) == (0, 0)
    assert grid_layout(3, 5) == (3, 1)
    assert grid_layout(21, 5) == (5, 5)
    assert sheet_size(21, 5, 320, 320, 8) == (5*320+6*8, 5*320+6*8)
def test_contact_sheet_draws():
    from PIL import Image
    with tempfile.TemporaryDirectory() as d:
        for i, size in enumerate([(100, 50), (50, 100), (80, 80)]):
            Image.new("RGB", size, (200, 100, 50)).save(os.path.join(d, f"{i}.png"))
        open(os.path.join(d, "note.txt"), "w").close()
        images = collect_images([d])
        assert [p.name for p in images] == ["0.png", "1.png", "2.png"]
        out = os.path.join(d, "sheet.png")
        make_sheet(images, out, cols=2, thumb=64, gap=4)
        with Image.open(out) as sheet:
            assert sheet.size == sheet_size(3, 2, 64, 64, 4) == (140, 140)
from word_count import count, speaking_seconds, check_limit
def test_word_count_mixed():
    c = count("Hello world 你好世界\nSecond line")
    assert c["words"] == 4 and c["cjk_chars"] == 4 and c["lines"] == 2
    assert c["chars_no_space"] == c["chars"] - 4
def test_word_count_empty():
    assert count("") == {"chars": 0, "chars_no_space": 0, "words": 0, "cjk_chars": 0, "lines": 0}
    assert speaking_seconds("") == 0
def test_word_count_limit_and_speaking():
    assert check_limit("x" * 1001, 1000) and check_limit("x" * 1000, 1000) == []
    assert 55 < speaking_seconds("字" * 260) < 65
from srt_shift import parse_ts, format_ts, shift_srt
def test_srt_shift_roundtrip():
    assert parse_ts("01:02:03,456") == 3723.456
    assert format_ts(3723.456) == "01:02:03,456"
    assert format_ts(0) == "00:00:00,000"
def test_srt_shift_later_and_earlier():
    srt = "1\n00:00:01,000 --> 00:00:03,500\nHello\n"
    out, clamped = shift_srt(srt, 1.5)
    assert "00:00:02,500 --> 00:00:05,000" in out and clamped == 0
    out, clamped = shift_srt(srt, -0.5)
    assert "00:00:00,500 --> 00:00:03,000" in out and clamped == 0
def test_srt_shift_clamps_negative():
    srt = "1\n00:00:00,200 --> 00:00:01,000\nHi\n"
    out, clamped = shift_srt(srt, -1.0)
    assert "00:00:00,000 --> 00:00:00,000" in out and clamped == 1
    assert "Hi" in out  # body text untouched
from srt_to_chapters import (parse_srt_cues, format_timestamp, clean_title,
                             auto_chapters, parse_markers, validate_chapters, render)
def test_chapters_format_timestamp():
    assert format_timestamp(0) == "00:00"
    assert format_timestamp(83) == "01:23"
    assert format_timestamp(3723) == "1:02:03"
def test_chapters_auto_from_srt():
    srt = ("1\n00:00:00,000 --> 00:00:03,000\nOpening line here\n\n"
           "2\n00:01:05,000 --> 00:01:08,000\nThe first mistake explained\n\n"
           "3\n00:02:10,000 --> 00:02:13,000\nThe fix step by step\n")
    chapters = auto_chapters(parse_srt_cues(srt), every=60)
    assert chapters[0][0] == 0 and len(chapters) == 3
    assert render(chapters).splitlines()[1].startswith("01:05 ")
    assert validate_chapters(chapters) == []
def test_chapters_markers_and_validation():
    chapters = parse_markers("00:00 Opening\n01:23 The mistake\n125 The fix\n")
    assert chapters == [(0, "Opening"), (83, "The mistake"), (125, "The fix")]
    assert validate_chapters([(5, "Late"), (8, "Too soon")]) != []
    assert any("at least 3" in w for w in validate_chapters([(0, "Only")]))
def test_chapters_clean_title():
    assert clean_title("<i>Hello</i>   world.") == "Hello world"
    assert len(clean_title("word " * 30)) <= 41
from srt_to_txt import parse_srt_cues as txt_cues, to_lines, to_paragraphs, format_mmss
def test_srt_to_txt_lines_and_timestamps():
    srt = ("1\n00:00:01,000 --> 00:00:03,000\n<i>Hello</i> world\n\n"
           "2\n00:01:05,000 --> 00:01:08,000\nSecond line\n")
    cues = txt_cues(srt)
    assert to_lines(cues) == ["Hello world", "Second line"]
    assert to_lines(cues, timestamps=True)[1] == "[01:05] Second line"
    assert format_mmss(3723) == "62:03"
def test_srt_to_txt_paragraphs_split_on_gap():
    srt = ("1\n00:00:00,000 --> 00:00:02,000\nOne.\n\n"
           "2\n00:00:02,500 --> 00:00:04,000\nTwo.\n\n"
           "3\n00:00:10,000 --> 00:00:12,000\nNew topic.\n")
    paras = to_paragraphs(txt_cues(srt), gap=2.0)
    assert paras == ["One. Two.", "New topic."]
from description_lint import lint, chapter_seconds
def test_description_lint_clean():
    text = ("Three small habits that make mornings calmer, each under five minutes.\n"
            "00:00 Why mornings feel rushed\n01:20 Habit one: lay it out tonight\n"
            "03:40 Habit two: one small win first\n"
            "Playlist: https://example.com/list\n#habits #cantonese\n")
    assert lint(text, title="Calmer Mornings") == []
    assert chapter_seconds("1:02:03") == 3723 and chapter_seconds("01:23") == 83
def test_description_lint_flags_problems():
    text = "My Title\n00:05 Start\nhttps://example.com\n#a #b #c #d\n"
    w = lint(text, title="My Title")
    assert any("repeats the title" in x for x in w)
    assert any("00:00" in x for x in w) and any("at least 3" in x for x in w)
    assert any("hashtags" in x for x in w) and any("bare URL" in x for x in w)
    assert lint("") == ["description is empty"]

from title_lint import lint as title_lint
def test_title_lint_clean():
    assert title_lint("3 Morning Habits That Stop the Rush") == []
    assert title_lint("點解朝早總係趕？三個習慣幫到你") == []
def test_title_lint_flags_problems():
    w = title_lint("MY VIDEO ABOUT STUFF!!! (watch now")
    assert any("CAPS" in x for x in w)
    assert any("stacked" in x for x in w)
    assert any("unbalanced" in x for x in w)
    assert any("topic" in x for x in w)
    assert title_lint("") == ["title is empty"]
    assert any("truncated" in x for x in title_lint("word " * 20))

from backup_manifest import build_manifest, verify_manifest
def test_backup_manifest_roundtrip(tmp_path=None):
    import tempfile, os
    with tempfile.TemporaryDirectory() as d:
        os.makedirs(os.path.join(d, "sub"))
        open(os.path.join(d, "a.txt"), "w").write("hello")
        open(os.path.join(d, "sub", "b.srt"), "w").write("cue")
        entries = build_manifest(d)
        assert sorted(entries) == ["a.txt", os.path.join("sub", "b.srt")]
        assert verify_manifest(entries, d) == []
def test_backup_manifest_detects_change_and_missing():
    import tempfile, os
    with tempfile.TemporaryDirectory() as d:
        p = os.path.join(d, "a.txt"); open(p, "w").write("hello")
        entries = build_manifest(d)
        open(p, "w").write("HELLO")
        assert any("CHANGED" in x for x in verify_manifest(entries, d))
        os.remove(p)
        assert verify_manifest(entries, d) == ["MISSING a.txt"]

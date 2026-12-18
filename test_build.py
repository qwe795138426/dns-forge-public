import unittest, tempfile, pathlib
import build

class Rules(unittest.TestCase):
    def test_invalid(self):
        for text in [b'', b'<html>', b'<!doctype html>', b'!#include other', b'\0']:
            with self.assertRaises(ValueError):list(build.rules(text,1))
    def test_provenance(self):
        from extract import extract
        with tempfile.TemporaryDirectory() as tmp:
            p=pathlib.Path(tmp)
            build.build([dict(name='demo',min_bytes=1)]*2,[b'a\nb\nb',b'b\nc'],p)
            for i,expect in [(1,[b'a',b'b']),(2,[b'b',b'c'])]:
                self.assertEqual([s for s in extract(p,i) if s and not s.startswith(b'!')],expect)
            self.assertFalse((p/'sources.zip').exists())
    def test_merge(self):
        lines=['||ads.test^','@@||ok.ads.test^','||ads.test^$badfilter','||a.test^$dnsrewrite=1.2.3.4','0.0.0.0 example.test','/te.st/']
        raw=('! title\r\n'+'\r\n'.join(lines)).encode()
        with tempfile.TemporaryDirectory() as tmp:
            p=pathlib.Path(tmp);info=build.build([dict(name='demo',min_bytes=1)]*2,[raw,raw],p)
            self.assertEqual(info['original'],2*len(lines))
            self.assertEqual(list(build.rules((p/'adguard.txt').read_bytes(),1)),lines)

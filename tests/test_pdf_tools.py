import unittest
from io import BytesIO
from pypdf import PdfWriter, PdfReader
from pypdf.generic import DecodedStreamObject, NameObject
from pdf_tools import transform, page_indices

def sample(n=1,width=1000,height=600,rotation=0):
    writer=PdfWriter()
    for i in range(n):
        p=writer.add_blank_page(width,height)
        stream=DecodedStreamObject()
        stream.set_data(b"1 0 0 rg 0 0 500 600 re f 0 0 1 rg 500 0 500 600 re f")
        p[NameObject("/Contents")]=writer._add_object(stream)
        if rotation: p.rotate(rotation)
    output=BytesIO();writer.write(output);return output.getvalue()

def run(op,files,opts=None):
    data,count=transform(op,files,opts)
    result=PdfReader(BytesIO(data))
    assert len(result.pages)==count
    return result

class Tests(unittest.TestCase):
    def test_merge(self):
        r=run("merge",[sample(2,1000,600),sample(3,400,500)])
        self.assertEqual(len(r.pages),5)
        self.assertEqual(float(r.pages[2].mediabox.width),400)
    def test_extract(self):
        r=run("extract",[sample(5)],{"range":"3,1-2,3"})
        self.assertEqual(len(r.pages),4)
    def test_range_invalid(self):
        for s in ("0","3-1","1,","a","6"):
            with self.assertRaises(ValueError): page_indices(s,5)
    def test_split_letter(self):
        r=run("split",[sample(2)],{"paper":"letter","gutter":2,"margin":5})
        self.assertEqual(len(r.pages),4)
        for p in r.pages:
            self.assertEqual(tuple(map(float,(p.mediabox.width,p.mediabox.height))),(612.,792.))
            self.assertTrue(p.get_contents().get_data())
    def test_original_split(self):
        r=run("split",[sample()],{"paper":"original","margin":0})
        self.assertEqual(tuple(map(float,(r.pages[0].mediabox.width,r.pages[0].mediabox.height))),(500.,600.))
    def test_vertical_rotated(self):
        r=run("split",[sample(rotation=90)],{"layout":"vertical","paper":"original","margin":0})
        self.assertAlmostEqual(float(r.pages[0].mediabox.width),600)
        self.assertAlmostEqual(float(r.pages[0].mediabox.height),500)
    def test_resize_a4(self):
        r=run("resize",[sample()],{"paper":"a4","orientation":"landscape"})
        self.assertAlmostEqual(float(r.pages[0].mediabox.width),841.8898)
        self.assertAlmostEqual(float(r.pages[0].mediabox.height),595.2756)
    def test_encrypted(self):
        w=PdfWriter();w.add_blank_page(100,100);w.encrypt("secret")
        b=BytesIO();w.write(b)
        with self.assertRaisesRegex(ValueError,"encrypted"):run("resize",[b.getvalue()])
    def test_too_much_trim(self):
        with self.assertRaisesRegex(ValueError,"invalid_crop"):
            run("split",[sample(width=100,height=200)],{"gutter":100})
if __name__=="__main__":unittest.main()

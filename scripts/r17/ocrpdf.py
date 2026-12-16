# OCR de PDFs escaneados con formato "Prueba Nro." -> palabras con coordenadas en puntos para prog.parse_pdf
import subprocess,csv,io,os,re,sys,hashlib
from pdfplumber.page import Page
K=3
CACHE='/home/claude/r17/ocrcache/';os.makedirs(CACHE,exist_ok=True)
def ocr_page(path,pno):
    key=hashlib.md5((path+str(pno)).encode()).hexdigest()
    tsv=CACHE+key+'.tsv'
    if not os.path.exists(tsv):
        png=CACHE+key
        subprocess.run(['pdftoppm','-r',str(72*K),'-png','-singlefile','-f',str(pno),'-l',str(pno),path,png],check=True)
        out=subprocess.run(['tesseract',png+'.png','-','-l','spa','--psm','11','tsv'],capture_output=True,text=True).stdout
        open(tsv,'w').write(out)
    R=list(csv.DictReader(io.StringIO(open(tsv).read()),delimiter='\t',quoting=csv.QUOTE_NONE))
    W=[]
    for w in R:
        t=(w.get('text') or '').strip()
        if not t or w['conf']=='-1':continue
        x0=int(w['left'])/K;top=int(w['top'])/K;wd=int(w['width'])/K;h=int(w['height'])/K
        W.append({'text':t,'x0':x0,'x1':x0+wd,'top':top,'bottom':top+h,'doctop':top,'upright':True,'direction':'ltr','fontname':'ocr'})
    return W
_ew=Page.extract_words
def install(path,force=False):
    def ew(self,*a,**k):
        W=_ew(self,*a,**k)
        if force or len(''.join(w['text'] for w in W))<50:
            W=ocr_page(path,self.page_number)
        return W
    Page.extract_words=ew

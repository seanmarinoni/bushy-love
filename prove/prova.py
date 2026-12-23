"""Prova l'app con due telefoni simulati e un database finto: python3 prove/prova.py
Servono playwright (chromium) e pillow. Le schermate finiscono in una cartella temporanea."""
import os,tempfile
QUI=os.path.dirname(os.path.abspath(__file__));APP=os.path.dirname(QUI);os.chdir(tempfile.mkdtemp());print('schermate in',os.getcwd())
import threading,http.server,functools
from playwright.sync_api import sync_playwright
from PIL import Image
H=functools.partial(http.server.SimpleHTTPRequestHandler,directory=APP);H.func.log_message=lambda *a:None
srv=http.server.ThreadingHTTPServer(('127.0.0.1',8123),H);threading.Thread(target=srv.serve_forever,daemon=True).start()
Image.new('RGB',(600,400),'#7a9').save('f.jpg')
with sync_playwright() as p:
    b=p.chromium.launch()
    c=b.new_context(viewport={'width':390,'height':780},locale='it-IT',service_workers='block',accept_downloads=True);er=[];mock=open(QUI+'/mock.js').read()
    c.route('**/supabase.js',lambda r:r.fulfill(body=mock,content_type='text/javascript'));c.route('**/fonts.g*/**',lambda r:r.abort())
    def tel(u):
        q=c.new_page();q.set_default_timeout(5000);q.on('pageerror',lambda e:er.append((u,str(e)+e.stack[:300])));q.goto(f'http://127.0.0.1:8123/?u={u}');return q
    s=tel(1);e=tel(2);s.screenshot(path='s0.png')
    s.fill('#loM','a@b.it');s.fill('#loP','x');s.keyboard.press('Enter');s.wait_for_selector('text=non corretta')
    for q in(s,e):q.fill('#loM','a@b.it');q.fill('#loP','ok');q.keyboard.press('Enter');q.wait_for_selector('#msg')
    e.fill('#msg','sto scriv');e.focus('#msg');s.fill('#msg','Ciao <b>amore</b>');s.keyboard.press('Enter');e.wait_for_selector('text=Ciao <b>amore</b>');print('bozza',e.input_value('#msg'),e.evaluate("document.activeElement.id"),s.evaluate('CALLS'))
    s.set_input_files('#fFoto','f.jpg') if False else None
    s.click('[data-a=fotochat]');s.set_input_files('#fFoto','f.jpg');e.wait_for_selector('.log img[src]')
    e.click('.m.s >> nth=0');e.click('[data-x="🔥"]');s.wait_for_selector('.cuore')
    s.evaluate('window.OFF=1');s.fill('#msg','offline');s.keyboard.press('Enter');s.wait_for_selector('text=Non salvato');s.evaluate('window.OFF=0');e.wait_for_selector('text=offline',timeout=9000);s.wait_for_function("document.querySelector('#stato').textContent===''");s.screenshot(path='s1.png')
    s.click('[data-a=menu]');s.screenshot(path='s2.png')
    with s.expect_download() as d:s.click('[data-v=txt]')
    print(open(d.value.path()).read())
    with s.expect_download() as d:s.click('[data-v=html]')
    assert 'data:image/jpeg' in open(d.value.path()).read();s.click('[data-a=chiudi]')
    for q in(s,e):q.click('nav [data-v=cre]');q.click('.vai[data-v=ob]')
    s.click('.rg button >> nth=0');s.fill('#obT','Casa');s.fill('#obS','budget\nzona');s.click('dialog .btn >> text=/^Salva$/');e.wait_for_selector('text=Casa');e.click('[data-a=apri]');e.check('.ck input >> nth=0');s.wait_for_selector('text=1/2')
    print('ob',s.evaluate("Object.values(JSON.parse(localStorage.DB)).filter(x=>x.tipo==='ob').length"))
    s.click('[aria-label=Indietro]');s.click('.vai[data-v=sal]');s.click('main .btn');s.fill('#saT','Casa');s.fill('#saM','3000');s.click('dialog .btn >> text=/^Salva$/');s.click('.salv >> text=Aggiungi');s.fill('#mvC','100');s.click('dialog .btn >> text=/^Salva$/')
    e.click('[aria-label=Indietro]');e.click('.vai[data-v=sal]');e.wait_for_selector('text=100 €')
    s.evaluate("(()=>{const d=JSON.parse(localStorage.DB);d['ai-5']={id:'ai-5',tipo:'ai',dati:{id:5,f:'n',r:'u',w:'s',t:'x'}};localStorage.DB=JSON.stringify(d)})()");s.reload();s.wait_for_selector('#msg');s.fill('#msg','Dopo');s.keyboard.press('Enter');s.wait_for_timeout(600)
    assert 'ai-5' in s.evaluate('localStorage.DB');s.click('nav [data-v=noi]');assert s.locator('text=Dialogo').count()==0;s.click('.duo [data-v=inti]');s.screenshot(path='s3.png');print('dialoghi vecchi conservati')
    s.click('nav [data-v=cre]');s.click('.vai[data-v=mat]');s.click('[aria-label="Condividi qualcosa"]');s.set_input_files('#fMat',{'name':'v.mp4','mimeType':'video/mp4','buffer':b'0'*50});s.click('dialog .btn >> text=/^Condividi$/');s.click('[data-a=apri]');s.wait_for_selector('video[src]')
    e.click('nav [data-v=cal]');s.click('nav [data-v=cal]');s.click('text=Inserisci o cambia i miei turni');s.click('.cod [data-v="2"]');s.click('.d:not(.fu) >> nth=5');s.click('text=Ho finito');s.click('.d:not(.fu) >> nth=5');assert s.locator('[data-w=e]').count()==0;s.click('dialog >> text=Chiudi');e.click('[aria-label="Mese dopo"]');e.click('.d:not(.fu) >> nth=5');e.click('[data-w=e][data-c="1"]');e.click('dialog >> text=Chiudi');e.click('[aria-label="Mese prima"]')
    e.click('[aria-label="Mese dopo"]');e.wait_for_selector('.d .t .e >> text=M');print('turni',e.locator('.d .t i').count())
    e.click('[data-v=imp]');e.fill('#imT','mezza');s.click('[data-v=imp]');s.fill('#imT','Cena');s.click('main .btn');e.wait_for_selector('text=Cena');print('campo',e.input_value('#imT'))
    s.click('main .mat');s.click('dialog >> text=Elimina');s.click('dialog >> text=Tocca ancora');e.wait_for_selector('text=Nessun impegno in arrivo')
    s.click('nav [data-v=noi]');e.click('nav [data-v=noi]');s.click('[data-a=nnoi]');s.fill('#noT','Il caffè');s.click('dialog .btn >> text=Scrivi');e.wait_for_selector('text=Il caffè')
    for x,y,k in((s,e,'vorrei'),(e,s,'peso')):
        x.click('[data-a=nnoi]');x.click(f'dialog [data-v={k}]');x.fill('#noT','Prova '+k);x.click('dialog .btn >> text=/^Scrivi$/');y.wait_for_selector('.num');assert x.locator('.num').count()==0
        y.click(f'main .seg [data-v={k}]');y.wait_for_selector('.num',state='detached');x.wait_for_selector('text=ha letto');assert y.locator('text=Ti ho letto').count()==0
    s.reload();s.wait_for_selector('#msg');s.click('nav [data-v=noi]');s.wait_for_timeout(200);print('numerini rimasti',s.locator('.num').count())
    s.click('nav [data-v=ric]');e.click('nav [data-v=ric]');s.click('[aria-label="Aggiungi foto"]');s.set_input_files('#fFoto','f.jpg');s.fill('#desc','Noi');s.click('dialog .btn >> text=Salva');e.wait_for_selector('.foto img[src]');e.wait_for_selector('text=Noi >> nth=1')
    c2=b.new_context(viewport={'width':390,'height':780},service_workers='block');c2.route('**/supabase.js',lambda r:r.fulfill(body=mock,content_type='text/javascript'))
    i=c2.new_page();i.on('pageerror',lambda e:er.append(str(e)));i.add_init_script("sessionStorage.IN=1");i.goto('http://127.0.0.1:8123/?u=2#access_token=x&type=invite');i.fill('#loP','lungalunga');i.click('[data-a=vedi]');i.screenshot(path='s3.png');i.click('text=Entra >> nth=-1');i.wait_for_selector('#msg');print('invito ok',i.url)
    i.evaluate("dispatchEvent(Object.assign(new Event('beforeinstallprompt',{cancelable:true}),{prompt(){window.P=1}}))");i.screenshot(path='s2.png');i.click('[data-a=instOra]');print(i.evaluate('P'))
    s.reload();s.wait_for_selector('#msg');s.wait_for_timeout(300);print('dopo riavvio',s.locator('.m').count(),s.evaluate("Object.keys(JSON.parse(localStorage.DB)).length"))
    print('errori',er,s.evaluate("document.documentElement.scrollWidth"))
o=Image.new('RGB',(1560,780))
for i in range(4):o.paste(Image.open(f's{i}.png'),(i*390,0))
o.save('all.png')

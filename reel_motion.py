"""Reel v2 da Brasilgás (02/12/2026, ajustes do Gabriel): vídeo/foto real em tela cheia, cores dessaturadas,
balões e títulos ANIMADOS (pop, slide, pulso do botão) e transições variadas.

Spec = lista de cenas. Cada cena tem um fundo e uma camada de texto:
  fundo  "VIDEO": "fotos/videos/x.mp4", "INI": 1.2, "LENTO": 1.25 (câmera lenta), "CROP": "820:1458:0:0"
     ou  "FOTO": "fotos/x.jpg", "PAN": [x0, y0, x1, y1] (0..1, posição do recorte no início e no fim; Ken Burns)
  "DUR": duração da cena (s)
  texto  "LOGO": true, "KICKER": "...", "KICK_Y": 300, "L1": "...", "L2": "...", "T_SIZE": 170,
         "INFO": "linha curta", "SOMBRA": true (degradê escuro no topo), "CTA": true, "CTA_SUB": "..."
  "TRANS": transição para a PRÓXIMA cena (xfade: fade, slideup, smoothleft, circleopen, wipeleft...)
Tudo o que é texto fica acima de y=1490 (faixa da legenda do Instagram livre).
Uso: python3 reel_motion.py spec.json saida.mp4 [--previa]   (--previa: só 1 quadro por cena, para conferir)
"""
import sys, json, pathlib, subprocess, tempfile, shutil
import estetica as E
from playwright.sync_api import sync_playwright

W, H, FPS = 1080, 1920, 30
GRADE = "eq=saturation=0.38:contrast=1.07:brightness=-0.03,vignette=PI/4.5"


def html(sp):
    ky = sp.get("KICK_Y", 330 if sp.get("LOGO") else 260)
    ts = sp.get("T_SIZE", 180)
    tit = ""
    if sp.get("L1") or sp.get("L2"):
        tit = (f'<div class="tit" style="top:{ky + 92}px"><div class="l1" data-fit style="font-size:{ts}px">{sp.get("L1","")}</div>'
               f'<div class="l2" data-fit style="font-size:{ts}px">{sp.get("L2","")}</div></div>')
    info_y = ky + 92 + ts * 1.85 + 20
    return f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;position:relative;background:transparent;font-family:Montserrat,sans-serif;color:#fff;overflow:hidden}}
.gt{{position:absolute;left:0;right:0;top:0;height:{ky + 92 + ts*1.85 + 90:.0f}px;background:linear-gradient(rgba(0,0,0,.75),rgba(0,0,0,.4) 70%,transparent);display:{'block' if sp.get('SOMBRA', True) else 'none'}}}
.gb{{position:absolute;left:0;right:0;top:1180px;height:360px;background:linear-gradient(transparent,rgba(0,0,0,.55) 45%,rgba(0,0,0,.55) 75%,transparent)}}
.logo{{position:absolute;left:50%;top:90px;width:400px;margin-left:-200px;box-shadow:0 10px 30px rgba(0,0,0,.5);
  animation:drop .55s cubic-bezier(.2,1.5,.4,1) both}}
.kick{{position:absolute;left:0;right:0;top:{ky}px;text-align:center}}
.kick span{{display:inline-block;background:#FFD23F;color:#D90812;font-weight:900;font-size:44px;letter-spacing:1px;padding:10px 36px;
  border-radius:14px;white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.5);text-transform:uppercase;
  animation:pop .5s cubic-bezier(.2,1.6,.4,1) .15s both, bob 1.8s ease-in-out .9s infinite}}
.tit{{position:absolute;left:0;right:0;display:flex;flex-direction:column;align-items:center;font-family:'Archivo Black';text-transform:uppercase;line-height:.92;letter-spacing:-2px}}
.tit div{{white-space:nowrap}}
.l1{{color:#E8141C;text-shadow:0 0 2px #000,0 8px 24px rgba(0,0,0,.8);animation:inL .5s cubic-bezier(.2,1.3,.4,1) .3s both}}
.l2{{color:#fff;text-shadow:0 10px 0 rgba(0,0,0,.4),0 14px 30px rgba(0,0,0,.7);animation:inR .5s cubic-bezier(.2,1.3,.4,1) .45s both}}
.info{{position:absolute;left:0;right:0;top:{info_y:.0f}px;text-align:center;font-weight:800;font-size:46px;text-shadow:0 3px 12px rgba(0,0,0,.9);
  animation:up .45s ease-out .75s both}}
.cta{{position:absolute;left:80px;right:80px;top:1300px;height:150px;animation:rise .5s cubic-bezier(.2,1.5,.4,1) .6s both}}
.cta>div{{width:100%;height:100%;background:#E30B13;border-radius:50px;display:flex;align-items:center;justify-content:center;gap:26px;
  box-shadow:0 12px 30px rgba(0,0,0,.6);animation:pulse 1s ease-in-out 1.3s infinite}}
.wa{{width:76px;height:76px;background:#25D366;border-radius:50%;padding:12px;flex:none;animation:ring 2s ease-in-out 1.3s infinite}}
.cta b{{display:block;font-family:Anton;font-size:70px;letter-spacing:4px;line-height:1}}
.cta span{{display:block;font-family:Anton;font-size:30px;letter-spacing:1px;text-align:center;margin-top:4px}}
@keyframes drop{{from{{transform:translateY(-90px);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes pop{{0%{{transform:scale(0) rotate(-14deg)}}70%{{transform:scale(1.12) rotate(0)}}100%{{transform:scale(1) rotate(-2deg)}}}}
@keyframes bob{{0%,100%{{transform:rotate(-2deg) translateY(0)}}50%{{transform:rotate(1deg) translateY(-6px)}}}}
@keyframes inL{{from{{transform:translateX(-120%);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes inR{{from{{transform:translateX(120%);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes up{{from{{transform:translateY(40px);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes rise{{from{{transform:translateY(260px) scale(.7);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes pulse{{0%,100%{{transform:scale(1)}}50%{{transform:scale(1.05)}}}}
@keyframes ring{{0%,60%,100%{{transform:rotate(0)}}70%{{transform:rotate(-14deg)}}80%{{transform:rotate(12deg)}}90%{{transform:rotate(-8deg)}}}}
</style></head><body><div class="gt"></div>{'<div class="gb"></div>' if sp.get("CTA", True) else ''}
{f'<img class="logo" src="{E.LOGO}">' if sp.get("LOGO") else ''}
{f'<div class="kick"><span>{sp["KICKER"]}</span></div>' if sp.get("KICKER") else ''}
{tit}
{f'<div class="info">{sp["INFO"]}</div>' if sp.get("INFO") else ''}
{f'<div class="cta"><div><div class="wa">{E.WA}</div><div><b>(91) 98222 7035</b><span>{sp.get("CTA_SUB","peça no WhatsApp")}</span></div></div></div>' if sp.get("CTA", True) else ''}
<script>document.querySelectorAll('[data-fit]').forEach(el=>{{let s=parseFloat(el.style.fontSize);
while(el.scrollWidth>960&&s>40){{s-=4;el.style.fontSize=s+'px';}}}});</script></body></html>"""


def quadros(sp, pasta, n, previa=False):
    pasta.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(html(sp), wait_until="networkidle"); pg.wait_for_timeout(200)
        idx = [int(n * 0.6)] if previa else range(n)
        for i in idx:
            pg.evaluate("t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t})", i * 1000 / FPS)
            pg.screenshot(path=str(pasta / f"{i:04d}.png"), omit_background=True)
        b.close()


def fundo(sp, saida, dur):
    if sp.get("VIDEO"):
        lento = sp.get("LENTO", 1)
        vf = f"setpts={lento}*PTS," + (f"crop={sp['CROP']}," if sp.get("CROP") else "") + f"scale={W}:{H},setsar=1,fps={FPS},{GRADE}"
        cmd = ["-ss", str(sp.get("INI", 0)), "-i", sp["VIDEO"], "-t", f"{dur}", "-vf", vf]
    else:
        from PIL import Image
        iw, ih = Image.open(sp["FOTO"]).size
        k = max(W / iw, H / ih) * sp.get("ZOOM", 1.15)
        sw, sh = int(iw * k) // 2 * 2, int(ih * k) // 2 * 2
        x0, y0, x1, y1 = sp.get("PAN", [0.5, 0.5, 0.5, 0.5])
        X = f"({sw - W})*({x0}+({x1}-{x0})*t/{dur})"
        Y = f"({sh - H})*({y0}+({y1}-{y0})*t/{dur})"
        vf = f"scale={sw}:{sh},crop={W}:{H}:x='{X}':y='{Y}',setsar=1,fps={FPS},{GRADE}"
        cmd = ["-loop", "1", "-i", sp["FOTO"], "-t", f"{dur}", "-vf", vf]
    subprocess.run(["ffmpeg", "-v", "error", "-y", *cmd, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(saida)], check=True)


def main(spec, saida, previa=False):
    tmp = pathlib.Path(tempfile.mkdtemp())
    clipes = []
    for i, sp in enumerate(spec):
        dur = sp["DUR"]; n = int(round(dur * FPS))
        bg = tmp / f"bg{i}.mp4"; fundo(sp, bg, dur)
        q = tmp / f"q{i}"; quadros(sp, q, n, previa)
        if previa:
            k = int(n * 0.6)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{k / FPS:.2f}", "-i", str(bg), "-i", str(q / f"{k:04d}.png"),
                            "-filter_complex", "overlay", "-frames:v", "1", str(pathlib.Path(saida).with_suffix(f".cena{i+1}.png"))], check=True)
            continue
        c = tmp / f"c{i}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(bg), "-framerate", str(FPS), "-i", str(q / "%04d.png"),
                        "-filter_complex", "[0:v][1:v]overlay=0:0:shortest=1,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast",
                        "-crf", "18", str(c)], check=True)
        clipes.append((c, dur, sp.get("TRANS", "fade")))
        shutil.rmtree(q)
    if previa:
        return
    ent, filt, ant, off = [], [], "[0:v]", 0.0
    for c, _, _ in clipes: ent += ["-i", str(c)]
    for i in range(1, len(clipes)):
        off += clipes[i - 1][1] - 0.45
        filt.append(f"{ant}[{i}:v]xfade=transition={clipes[i-1][2]}:duration=0.45:offset={off:.2f}[x{i}]"); ant = f"[x{i}]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(filt) + f";{ant}format=yuv420p[v]", "-map", "[v]",
                    "-r", str(FPS), "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-movflags", "+faststart", str(saida)], check=True)


if __name__ == "__main__":
    main(json.loads(pathlib.Path(sys.argv[1]).read_text()), sys.argv[2], "--previa" in sys.argv)

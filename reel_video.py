"""Reel com vídeo real em tela cheia + camada de texto da estética nova (02/12/2026).

Spec = lista de cenas:
  {"VIDEO": "fotos/videos/x.mp4", "INI": 0, "DUR": 4.8, "CROP": "820:1458:0:0" (opcional, ffmpeg crop antes de escalar),
   "KICKER": "...", "L1": "...", "L2": "...", "LOGO": true, "TOPO": true (título no topo; false = só kicker em KICK_Y),
   "KICK_Y": 620, "CTA": false (sem botão), "CTA_SUB": "..."}
  ou {"CARTAO": {spec da estetica.py}, "DUR": 4}  → cena final feita com estetica.video.
Textos ficam acima de y=1490 (faixa que a legenda do Instagram cobre fica livre).
Uso: python3 reel_video.py spec.json saida.mp4
"""
import sys, json, pathlib, subprocess, tempfile
import estetica as E

W, H, TRANS = 1080, 1920, 0.5


def camada(sp, saida):
    topo = sp.get("TOPO", True)
    logo = sp.get("LOGO", True) and topo
    ky = 300 if topo else sp.get("KICK_Y", 620)
    h = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:{W}px;height:{H}px;position:relative;background:transparent;font-family:Montserrat,sans-serif;color:#fff;overflow:hidden}}
.gt{{position:absolute;left:0;right:0;top:0;height:{820 if topo else 0}px;background:linear-gradient(rgba(0,0,0,.82),rgba(0,0,0,.55) 60%,transparent)}}
.gb{{display:{"block" if sp.get("CTA", True) else "none"};position:absolute;left:0;right:0;top:1150px;height:400px;background:linear-gradient(transparent,rgba(0,0,0,.6) 45%,rgba(0,0,0,.6) 80%,transparent)}}
.kick{{position:absolute;left:50%;top:{ky}px;transform:translateX(-50%) rotate(-2deg);background:#FFD23F;color:#D90812;font-weight:900;font-size:44px;
  letter-spacing:1px;padding:10px 36px;border-radius:14px;white-space:nowrap;box-shadow:0 8px 20px rgba(0,0,0,.5);text-transform:uppercase}}
.tit{{position:absolute;left:0;right:0;top:{ky+90}px;display:flex;flex-direction:column;align-items:center;font-family:'Archivo Black';text-transform:uppercase;line-height:.92;letter-spacing:-2px}}
.tit div{{white-space:nowrap}}
.l1{{color:#E8141C;text-shadow:0 0 2px #000,0 8px 24px rgba(0,0,0,.8)}}
.l2{{color:#fff;text-shadow:0 10px 0 rgba(0,0,0,.4),0 14px 30px rgba(0,0,0,.7)}}
.cta{{position:absolute;left:80px;right:80px;top:1300px;height:150px;background:#E30B13;border-radius:50px;display:flex;align-items:center;justify-content:center;gap:26px;box-shadow:0 12px 30px rgba(0,0,0,.6)}}
.cta .wa{{width:76px;height:76px;background:#25D366;border-radius:50%;padding:12px;flex:none}}
.cta b{{display:block;font-family:Anton;font-size:70px;letter-spacing:4px;line-height:1}}
.cta span{{display:block;font-family:Anton;font-size:30px;letter-spacing:1px;text-align:center;margin-top:4px}}
</style></head><body><div class="gt"></div><div class="gb"></div>
{f'<img src="{E.LOGO}" style="position:absolute;left:50%;top:90px;width:400px;transform:translateX(-50%);box-shadow:0 10px 30px rgba(0,0,0,.5)">' if logo else ''}
{f'<div class="kick">{sp["KICKER"]}</div>' if sp.get("KICKER") else ''}
{f'<div class="tit"><div class="l1" data-fit>{sp.get("L1","")}</div><div class="l2" data-fit>{sp.get("L2","")}</div></div>' if topo else ''}
{f'<div class="cta"><div class="wa">{E.WA}</div><div><b>(91) 98222 7035</b><span>{sp.get("CTA_SUB","peça no WhatsApp")}</span></div></div>' if sp.get("CTA", True) else ''}
<script>document.querySelectorAll('[data-fit]').forEach(el=>{{let s={sp.get('T_SIZE',180)};el.style.fontSize=s+'px';
while(el.scrollWidth>960&&s>40){{s-=4;el.style.fontSize=s+'px';}}}});</script></body></html>"""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.set_content(h, wait_until="networkidle"); pg.wait_for_timeout(150)
        pg.screenshot(path=str(saida), omit_background=True); b.close()


def cena(sp, saida, tmp, i):
    if "CARTAO" in sp:
        # botão sobe para fora da faixa da legenda (y<1490); botijão menor para caber
        E.FORMATOS["story"].update(cta_y=1310, prod_w=420, prod_x=330)
        E.video(sp["CARTAO"], "story", saida, dur=sp.get("DUR", 4))
        return
    png = tmp / f"o{i}.png"; camada(sp, png)
    vf = (f"crop={sp['CROP']}," if sp.get("CROP") else "") + f"scale={W}:{H},setsar=1,fps=30[v];[v][1:v]overlay=0:0,format=yuv420p"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sp.get("INI", 0)), "-t", str(sp["DUR"]), "-i", sp["VIDEO"], "-i", str(png),
                    "-filter_complex", vf, "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", str(saida)], check=True)


def main(spec, saida):
    tmp = pathlib.Path(tempfile.mkdtemp())
    clipes, durs = [], []
    for i, sp in enumerate(spec):
        c = tmp / f"c{i}.mp4"; cena(sp, c, tmp, i); clipes.append(c)
        durs.append(float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(c)])))
    ent, filt, ant, off = [], [], "[0:v]", 0.0
    for c in clipes: ent += ["-i", str(c)]
    for i in range(1, len(clipes)):
        off += durs[i - 1] - TRANS
        filt.append(f"{ant}[{i}:v]xfade=transition=fade:duration={TRANS}:offset={off:.2f}[x{i}]"); ant = f"[x{i}]"
        off -= 0  # offsets acumulam sobre a timeline já encurtada
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(filt) + f";{ant}format=yuv420p[v]", "-map", "[v]",
                    "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-movflags", "+faststart", str(saida)], check=True)


if __name__ == "__main__":
    main(json.loads(pathlib.Path(sys.argv[1]).read_text()), sys.argv[2])

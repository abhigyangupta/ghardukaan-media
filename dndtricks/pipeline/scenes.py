from reel import *
DATE_CHIP = "28 NOV"
PRICE_NOTE = "Prices as on 28 Nov 2026 · may change"


def fit(txt, size, maxw=960, w="Bold"):
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    while size > 40 and d.textlength(txt, font=F(size, w)) > maxw: size -= 6
    return F(size, w)

def fade_out(t, dur, last=0.25):
    return 1 - prog(t, dur - last, last)

# ---------------- hook for list reels ----------------
def hook_scene(chip, big, big2, sub, emojis, dur, t0=0):
    def draw(t):
        im = base(t0 + t); header(im, DATE_CHIP)
        k = fade_out(t, dur)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(lay)
        p = out_cubic(prog(t, 0.0, .35))
        if p > 0:
            f = F(40); tw = d.textlength(chip, font=f)
            d.rounded_rectangle([540-tw/2-36, 470, 540+tw/2+36, 540], radius=35, fill=(*AMBER, int(255*p)))
            d.text((540, 506), chip, font=f, fill=(65, 36, 2, int(255*p)), anchor="mm")
        text_rise(lay, (540, 720), big, fit(big, 190), WHITE, prog(t, .12, .4))
        text_rise(lay, (540, 900), big2, fit(big2, 150), AMBER, prog(t, .28, .4))
        text_rise(lay, (540, 1050), sub, F(44, "Medium"), (220, 240, 233), prog(t, .5, .4), dist=30)
        n = len(emojis); gap = 170; x0 = 540 - gap*(n-1)/2
        for i, e in enumerate(emojis):
            q = prog(t, .7 + i*.09, .35)
            if q > 0:
                cx, cy = x0 + i*gap, 1270 + 10*math.sin(t*3 + i)
                ImageDraw.Draw(lay).ellipse([cx-72, cy-72, cx+72, cy+72], fill=(255, 255, 255, int(40*min(1, q*2))))
                paste_scaled(lay, emoji(e, 96), cx, cy, out_back(q), 1)
        if k < 1:
            a = lay.getchannel("A").point(lambda v: int(v*k)); lay.putalpha(a)
        im.alpha_composite(lay)
        return im
    return draw

# ---------------- deal card ----------------
def deal_scene(deal, idx, total, dur, t0=0, date_txt=None):
    date_txt = date_txt or DATE_CHIP
    badge = badge_sprite(deal["pct"])
    emo = emoji(deal["emoji"], 300)
    photo = None
    lp = deal.get("local_img")
    if lp and os.path.exists(lp):
        ph = Image.open(lp).convert("RGB")
        from PIL import ImageChops
        diff = ImageChops.difference(ph, Image.new("RGB", ph.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 18 else 0)
        bb = diff.getbbox()
        if bb:
            pad = int(0.04 * max(bb[2]-bb[0], bb[3]-bb[1]))
            ph = ph.crop((max(0, bb[0]-pad), max(0, bb[1]-pad), min(ph.width, bb[2]+pad), min(ph.height, bb[3]+pad)))
        ph = ph.convert("RGBA")
        # white background products: fit inside 780x420 box
        r = min(760/ph.width, 400/ph.height); photo = ph.resize((int(ph.width*r), int(ph.height*r)), Image.LANCZOS)
        m = Image.new("L", photo.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, photo.width-1, photo.height-1], radius=26, fill=255)
        photo.putalpha(m)
    mrp, price = deal["mrp"], deal["price"]
    def draw(t):
        im = base(t0 + t); header(im, date_txt)
        ein = out_cubic(prog(t, 0, .42))
        eout = in_out(prog(t, dur - .28, .28))
        dx = int((1 - ein) * 1100 - eout * 1150)
        card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        X0, Y0, X1, Y1 = 80, 240, 1000, 1380
        shadow_card(card, (X0, Y0, X1, Y1))
        d = ImageDraw.Draw(card)
        d.rounded_rectangle([X0+36, Y0+36, X1-36, Y0+516], radius=40, fill=WHITE if photo else TINT, outline=(230, 236, 233) if photo else None, width=3)
        # store chip
        f = F(30); s = deal["store"].upper(); tw = d.textlength(s, font=f)
        d.rounded_rectangle([X0+64, Y0+64, X0+64+tw+48, Y0+116], radius=26, fill=TEAL)
        d.text((X0+64+(tw+48)/2, Y0+91), s, font=f, fill=WHITE, anchor="mm")
        # emoji
        ep = out_back(prog(t, .2, .45))
        if photo is not None:
            zoom = 0.92 + 0.08*ep + 0.025*prog(t, .6, dur)   # pop in, then slow push
            paste_scaled(card, photo, 540, Y0+312, max(.01, zoom*min(1, ep*1.2)), min(1, ep*1.5))
        else:
            paste_scaled(card, emo, 540, Y0+290 + 12*math.sin(t*2.4), max(.01, ep))
        # name
        fn = F(54); lines = wrap(d, deal["name"], fn, 800)[:2]
        for i, ln in enumerate(lines):
            text_rise(card, (540, Y0+590 + i*72), ln, fn, INK, prog(t, .3 + i*.06, .35), dist=24)
        ny = Y0 + 590 + 72*len(lines)
        # MRP + strike
        mp = prog(t, .45, .3)
        mrp_txt = f"MRP {rupee(mrp)}"; fm = F(50, "Medium")
        text_rise(card, (540, ny+50), mrp_txt, fm, GREY, mp, dist=16)
        sp = out_cubic(prog(t, .75, .3))
        if sp > 0:
            mw = d.textlength(mrp_txt, font=fm)
            d.line([540-mw/2-8, ny+52, 540-mw/2-8 + (mw+16)*sp, ny+52], fill=(214, 64, 52), width=7)
        # count-up price
        cp = out_cubic(prog(t, .75, .7))
        if cp > 0:
            val = mrp + (price - mrp) * cp
            txt = rupee(val)
            lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ImageDraw.Draw(lay).text((540, ny+190), txt, font=F(160), fill=(*TEAL, int(255*min(1, cp*3))), anchor="mm")
            card.alpha_composite(lay)
        # savings chip
        sv = prog(t, 1.4, .3)
        if sv > 0:
            e = out_back(sv)
            s2 = f"You save {rupee(mrp-price)}"; f2 = F(38)
            chip = Image.new("RGBA", (700, 110), (0, 0, 0, 0)); cd = ImageDraw.Draw(chip)
            tw2 = cd.textlength(s2, font=f2)
            cd.rounded_rectangle([350-tw2/2-34, 20, 350+tw2/2+34, 90], radius=35, fill=(253, 240, 219))
            cd.text((350, 55), s2, font=f2, fill=(150, 85, 5), anchor="mm")
            paste_scaled(card, chip, 540, ny+330, e)
        # badge pop
        bp = prog(t, .55, .45)
        if bp > 0:
            paste_scaled(card, badge, X1-96, Y0+96, out_back(bp, 2.4)*0.70, 1, rot=-12 + 4*math.sin(t*2))
        if abs(dx) < W:
            if dx >= 0: im.alpha_composite(card.crop((0, 0, W-dx, H)), (dx, 0))
            else: im.alpha_composite(card.crop((-dx, 0, W, H)), (0, 0))
        # progress pills
        d2 = ImageDraw.Draw(im)
        pw, gap = 70, 18; x0 = 540 - (total*pw + (total-1)*gap)/2
        for i in range(total):
            x = x0 + i*(pw+gap)
            col = AMBER if i == idx else ((255, 255, 255) if i < idx else (255, 255, 255, 70))
            if i < idx: col = (255, 255, 255)
            d2.rounded_rectangle([x, 1446, x+pw, 1458], radius=6, fill=col if i <= idx else (60, 120, 104))
        d2.text((540, 1505), PRICE_NOTE, font=F(30, "Regular"), fill=(170, 205, 194), anchor="mm")
        return im
    return draw

# ---------------- outro ----------------
def outro_scene(l1, l2, dur, t0=0):
    lg = logo(240)
    def draw(t):
        im = base(t0 + t); d = ImageDraw.Draw(im)
        paste_scaled(im, lg, 540, 560, out_back(prog(t, 0, .45)))
        text_rise(im, (540, 800), l1, F(76), WHITE, prog(t, .2, .4))
        text_rise(im, (540, 895), l2, F(76), WHITE, prog(t, .3, .4))
        q = prog(t, .55, .4)
        if q > 0:
            pill = Image.new("RGBA", (860, 200), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
            pd.rounded_rectangle([30, 30, 830, 170], radius=70, fill=AMBER)
            pd.text((430, 100), "dndtricks.com", font=F(78), fill=(65, 36, 2), anchor="mm")
            pulse = 1 + 0.03*math.sin(max(0, t-1)*6) if t > 1 else 1
            paste_scaled(im, pill, 540, 1080, out_back(q)*pulse)
        text_rise(im, (540, 1240), "Link in bio  ·  Save for later", F(42, "Medium"), (200, 232, 221), prog(t, .8, .4), dist=24)
        return im
    return draw

# ---------------- explainer scenes ----------------
def tag_sprite(mrp_strike=0.0, show_real=0.0):
    S = Image.new("RGBA", (760, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(S)
    # tag shape with notch + hole
    d.polygon([(120, 40), (720, 40), (720, 480), (120, 480), (20, 260)], fill=WHITE)
    d.ellipse([86, 236, 134, 284], fill=DEEP)
    d.text((420, 120), "EXAMPLE LISTING", font=F(30, "Medium"), fill=GREY, anchor="mm")
    fm = F(64, "Medium"); txt = "MRP ₹4,999"
    d.text((420, 210), txt, font=fm, fill=INK if mrp_strike == 0 else GREY, anchor="mm")
    if mrp_strike > 0:
        w = d.textlength(txt, font=fm)
        d.line([420-w/2-6, 214, 420-w/2-6 + (w+12)*mrp_strike, 214], fill=(214, 64, 52), width=8)
    d.text((420, 340), "₹999", font=F(130), fill=TEAL, anchor="mm")
    return S

def ex_hook(dur, t0=0):
    badge = badge_sprite(80)
    def draw(t):
        im = base(t0 + t); header(im, None)
        k = fade_out(t, dur)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        text_rise(lay, (540, 400), "Is that", F(120), WHITE, prog(t, 0, .35))
        text_rise(lay, (540, 540), "80% OFF", F(170), AMBER, prog(t, .15, .35))
        text_rise(lay, (540, 690), "actually real?", F(120), WHITE, prog(t, .3, .35))
        tp = out_cubic(prog(t, .5, .5))
        paste_scaled(lay, tag_sprite(), 540, 1100 + 80*(1-tp), 1.0*max(.01, tp), tp, rot=-4)
        bp = prog(t, .9, .4)
        if bp > 0: paste_scaled(lay, badge, 860, 900, out_back(bp, 2.4)*.8, 1, rot=12 + 4*math.sin(t*3))
        if k < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v*k)))
        im.alpha_composite(lay); return im
    return draw

def ex_inflate(dur, t0=0, real_at=1.4):
    def draw(t):
        im = base(t0 + t); header(im, None)
        k = fade_out(t, dur)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        text_rise(lay, (540, 380), "Some listings", F(96), WHITE, prog(t, 0, .35))
        text_rise(lay, (540, 495), "pump up the MRP", F(96), AMBER, prog(t, .12, .35))
        st = out_cubic(prog(t, .8, .45))
        paste_scaled(lay, tag_sprite(mrp_strike=st), 540, 900, 1.0, 1, rot=-4)
        rp = prog(t, real_at, .4)
        if rp > 0:
            c = Image.new("RGBA", (820, 170), (0, 0, 0, 0)); cd = ImageDraw.Draw(c)
            cd.rounded_rectangle([10, 10, 810, 160], radius=40, fill=(253, 240, 219))
            cd.text((410, 62), "Usual selling price: ₹1,199", font=F(36, "Medium"), fill=(150, 85, 5), anchor="mm")
            cd.text((410, 118), "Real saving: only ~17%", font=F(46), fill=(110, 60, 2), anchor="mm")
            paste_scaled(lay, c, 540, 1270, out_back(rp))
        text_rise(lay, (540, 1440), "…so the discount looks bigger than it is.", F(40, "Medium"), (210, 236, 228), prog(t, real_at + .5, .4), dist=20)
        if k < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v*k)))
        im.alpha_composite(lay); return im
    return draw

def ex_checks(dur, t0=0, row_at=(.6, 1.15, 1.7, 2.25)):
    rows = [("No MRP? It doesn't get listed", "🏷️"),
            ("Prices tracked every single day", "📈"),
            ("Dead links checked every 6 hours", "🔗"),
            ("Every deal gets a quality score", "⭐")]
    def draw(t):
        im = base(t0 + t); header(im, None)
        k = fade_out(t, dur)
        lay = Image.new("RGBA", im.size, (0, 0, 0, 0))
        text_rise(lay, (540, 360), "On DNDTricks,", F(92), WHITE, prog(t, 0, .35))
        text_rise(lay, (540, 470), "every deal is checked", F(80), AMBER, prog(t, .12, .35))
        for i, (txt, e) in enumerate(rows):
            p = prog(t, row_at[i] - .15, .4)
            if p <= 0: continue
            ep = out_cubic(p); y = 650 + i*200; x = int(80 + (1-ep)*200)
            row = Image.new("RGBA", (920, 170), (0, 0, 0, 0)); rd = ImageDraw.Draw(row)
            rd.rounded_rectangle([0, 0, 919, 169], radius=40, fill=WHITE)
            rd.ellipse([28, 30, 138, 140], fill=TINT)
            row.alpha_composite(emoji(e, 64), (51, 53))
            lines = wrap(rd, txt, F(44), 600)
            for j, ln in enumerate(lines):
                rd.text((170, 85 + (j - (len(lines)-1)/2)*54), ln, font=F(44), fill=INK, anchor="lm")
            cp = out_back(prog(t, row_at[i] + .35, .3))
            if cp > 0:
                ck = Image.new("RGBA", (90, 90), (0, 0, 0, 0)); kd = ImageDraw.Draw(ck)
                kd.ellipse([0, 0, 89, 89], fill=TEAL)
                kd.line([(24, 47), (39, 62), (66, 30)], fill=WHITE, width=10, joint="curve")
                paste_scaled(row, ck, 845, 85, cp)
            row.putalpha(row.getchannel("A").point(lambda v: int(v*ep)))
            lay.alpha_composite(row, (x, y))
        if k < 1: lay.putalpha(lay.getchannel("A").point(lambda v: int(v*k)))
        im.alpha_composite(lay); return im
    return draw


# ---------------- "Guess the price" quiz card ----------------
def guess_scene(deal, idx, total, dur, t0=0, ask_at=1.2, count_at=2.2, reveal_at=3.4):
    """Product + MRP, 'Guess the price?', 3-2-1 countdown (count_at..reveal_at), then price reveal."""
    badge = badge_sprite(deal["pct"]); emo = emoji(deal["emoji"], 300)
    photo = None
    lp = deal.get("local_img")
    if lp and os.path.exists(lp):
        from PIL import ImageChops
        ph = Image.open(lp).convert("RGB")
        diff = ImageChops.difference(ph, Image.new("RGB", ph.size, (255, 255, 255))).convert("L").point(lambda v: 255 if v > 18 else 0)
        bb = diff.getbbox()
        if bb:
            pad = int(0.04 * max(bb[2]-bb[0], bb[3]-bb[1]))
            ph = ph.crop((max(0, bb[0]-pad), max(0, bb[1]-pad), min(ph.width, bb[2]+pad), min(ph.height, bb[3]+pad)))
        r = min(760/ph.width, 400/ph.height); photo = ph.convert("RGBA").resize((int(ph.width*r), int(ph.height*r)), Image.LANCZOS)
        m = Image.new("L", photo.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, photo.width-1, photo.height-1], radius=26, fill=255); photo.putalpha(m)
    mrp, price = deal["mrp"], deal["price"]
    def draw(t):
        im = base(t0 + t); header(im, DATE_CHIP)
        d0 = ImageDraw.Draw(im)
        # round pill on top
        f = F(40); lab = f"ROUND {idx+1} OF {total}"; tw = d0.textlength(lab, font=f)
        ein = out_cubic(prog(t, 0, .42)); eout = in_out(prog(t, dur - .28, .28))
        dx = int((1 - ein) * 1100 - eout * 1150)
        card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        X0, Y0, X1, Y1 = 80, 240, 1000, 1380
        shadow_card(card, (X0, Y0, X1, Y1)); d = ImageDraw.Draw(card)
        d.rounded_rectangle([X0+36, Y0+36, X1-36, Y0+516], radius=40, fill=WHITE if photo else TINT, outline=(230, 236, 233) if photo else None, width=3)
        ep = out_back(prog(t, .2, .45))
        if photo is not None: paste_scaled(card, photo, 540, Y0+312, max(.01, (0.92+0.08*ep)*min(1, ep*1.2)), min(1, ep*1.5))
        else: paste_scaled(card, emo, 540, Y0+290, max(.01, ep))
        fn = F(54); lines = wrap(d, deal["name"], fn, 800)[:2]
        for i, ln in enumerate(lines): text_rise(card, (540, Y0+590+i*72), ln, fn, INK, prog(t, .3+i*.06, .35), dist=24)
        ny = Y0 + 590 + 72*len(lines)
        mrp_txt = f"MRP {rupee(mrp)}"; fm = F(54, "Medium")
        text_rise(card, (540, ny+50), mrp_txt, fm, GREY, prog(t, .45, .3), dist=16)
        rv = prog(t, reveal_at, .35)
        if rv > 0:
            mw = d.textlength(mrp_txt, font=fm)
            d.line([540-mw/2-8, ny+54, 540-mw/2-8 + (mw+16)*out_cubic(rv), ny+54], fill=(214, 64, 52), width=7)
        cy = ny + 200
        if t < reveal_at:
            q = prog(t, ask_at, .35)
            ph_a = prog(t, .7, .3) * (1 - q)
            if ph_a > 0:
                ImageDraw.Draw(card).text((540, cy), "₹ ? ? ?", font=F(150), fill=(200, 205, 202), anchor="mm")
            if q > 0:
                # amber question bubble with countdown
                bub = Image.new("RGBA", (760, 220), (0, 0, 0, 0)); bd = ImageDraw.Draw(bub)
                bd.rounded_rectangle([10, 10, 750, 210], radius=100, fill=AMBER)
                if t < count_at:
                    bd.text((380, 110), "Guess the price?", font=F(66), fill=(65, 36, 2), anchor="mm")
                else:
                    n = 3 - min(2, int((t - count_at) / max(.3, (reveal_at - count_at) / 3)))
                    local = ((t - count_at) / max(.3, (reveal_at - count_at) / 3)) % 1
                    bd.text((380, 110), str(n), font=F(int(150 * (1.25 - 0.25*out_cubic(min(1, local*2.5))))), fill=(65, 36, 2), anchor="mm")
                wob = 1 + 0.03*math.sin(t*9) if t < count_at else 1
                paste_scaled(card, bub, 540, cy, out_back(q)*wob)
        else:
            e = out_back(prog(t, reveal_at, .45), 2.2)
            pr = Image.new("RGBA", (900, 230), (0, 0, 0, 0))
            ImageDraw.Draw(pr).text((450, 115), rupee(price), font=F(180), fill=TEAL, anchor="mm")
            paste_scaled(card, pr, 540, cy, max(.01, e))
            # sparkle burst
            sp = prog(t, reveal_at, .6)
            if 0 < sp < 1:
                for k in range(14):
                    a = k * 2*math.pi/14; rr = 150 + 260*out_cubic(sp)
                    x, y = 540 + rr*math.cos(a), cy + 0.55*rr*math.sin(a)
                    s = 14*(1-sp)
                    d.ellipse([x-s, y-s, x+s, y+s], fill=AMBER if k % 2 else TEAL)
            sv = prog(t, reveal_at + .45, .3)
            if sv > 0:
                s2 = f"You save {rupee(mrp-price)}"; f2 = F(38)
                chip = Image.new("RGBA", (700, 110), (0, 0, 0, 0)); cd = ImageDraw.Draw(chip); tw2 = cd.textlength(s2, font=f2)
                cd.rounded_rectangle([350-tw2/2-34, 20, 350+tw2/2+34, 90], radius=35, fill=(253, 240, 219))
                cd.text((350, 55), s2, font=f2, fill=(150, 85, 5), anchor="mm")
                paste_scaled(card, chip, 540, cy+150, out_back(sv))
            bp = prog(t, reveal_at + .2, .45)
            if bp > 0: paste_scaled(card, badge, X1-96, Y0+96, out_back(bp, 2.4)*0.70, 1, rot=-12 + 4*math.sin(t*2))
        if abs(dx) < W:
            if dx >= 0: im.alpha_composite(card.crop((0, 0, W-dx, H)), (dx, 0))
            else: im.alpha_composite(card.crop((-dx, 0, W, H)), (0, 0))
        d2 = ImageDraw.Draw(im)
        d2.rounded_rectangle([540-tw/2-30, 1420, 540+tw/2+30, 1484], radius=32, fill=TEAL)
        d2.text((540, 1452), lab, font=f, fill=WHITE, anchor="mm")
        d2.text((540, 1525), PRICE_NOTE, font=F(30, "Regular"), fill=(170, 205, 194), anchor="mm")
        return im
    return draw


# ---------------- tip / hack card (format "tips") ----------------
def tip_scene(tip, idx, total, dur, t0=0, label="TRICK"):
    """tip = {"emoji", "title", "body", "chip" (optional highlight)}: numbered hack card that slides in/out."""
    emo = emoji(tip["emoji"], 190)
    def draw(t):
        im = base(t0 + t); header(im, DATE_CHIP)
        ein = out_cubic(prog(t, 0, .42)); eout = in_out(prog(t, dur - .28, .28))
        dx = int((1 - ein) * 1100 - eout * 1150)
        card = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        X0, Y0, X1, Y1 = 80, 300, 1000, 1330
        shadow_card(card, (X0, Y0, X1, Y1)); d = ImageDraw.Draw(card)
        # number pill
        f = F(40); lab = f"{label} {idx+1}"; tw = d.textlength(lab, font=f)
        d.rounded_rectangle([540-tw/2-40, Y0-36, 540+tw/2+40, Y0+36], radius=36, fill=AMBER)
        d.text((540, Y0), lab, font=f, fill=(65, 36, 2), anchor="mm")
        # emoji bubble
        ep = out_back(prog(t, .15, .45))
        d.ellipse([540-150, Y0+90, 540+150, Y0+390], fill=TINT)
        paste_scaled(card, emo, 540, Y0+240 + 8*math.sin(t*2.4), max(.01, ep))
        # title + body + chip, centred as one block below the emoji
        ft = F(84); tl = wrap(d, tip["title"], ft, 820)
        if len(tl) > 2: ft = F(68); tl = wrap(d, tip["title"], ft, 840)
        tl = tl[:3]
        fb = F(52, "Medium"); bl = wrap(d, tip.get("body", ""), fb, 820)[:4] if tip.get("body") else []
        th = len(tl)*(ft.size + 16); bh = len(bl)*68; ch = 120 if tip.get("chip") else 0
        top, bot = Y0 + 420, Y1 - 40
        y = top + max(0, ((bot - top) - (th + 30 + bh + (40 + ch if ch else 0))) / 2) + ft.size/2
        for i, ln in enumerate(tl):
            text_rise(card, (540, y), ln, ft, INK, prog(t, .3 + i*.06, .35), dist=24); y += ft.size + 16
        y += 30 - (ft.size + 16)/2 + 34
        for i, ln in enumerate(bl):
            text_rise(card, (540, y), ln, fb, GREY, prog(t, .55 + i*.08, .35), dist=18); y += 68
        if tip.get("chip"):
            sv = prog(t, 1.1, .3)
            if sv > 0:
                s2 = tip["chip"]; f2 = F(44)
                chip = Image.new("RGBA", (960, 130), (0, 0, 0, 0)); cd = ImageDraw.Draw(chip); tw2 = cd.textlength(s2, font=f2)
                cd.rounded_rectangle([480-tw2/2-40, 22, 480+tw2/2+40, 108], radius=43, fill=(253, 240, 219))
                cd.text((480, 65), s2, font=f2, fill=(150, 85, 5), anchor="mm")
                paste_scaled(card, chip, 540, y + 40, out_back(sv))
        if abs(dx) < W:
            if dx >= 0: im.alpha_composite(card.crop((0, 0, W-dx, H)), (dx, 0))
            else: im.alpha_composite(card.crop((-dx, 0, W, H)), (0, 0))
        d2 = ImageDraw.Draw(im)
        pw, gap = 70, 18; x0 = 540 - (total*pw + (total-1)*gap)/2
        for i in range(total):
            x = x0 + i*(pw+gap)
            d2.rounded_rectangle([x, 1446, x+pw, 1458], radius=6, fill=AMBER if i == idx else ((255, 255, 255) if i < idx else (60, 120, 104)))
        return im
    return draw

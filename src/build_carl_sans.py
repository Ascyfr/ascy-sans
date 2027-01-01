import math
import os
import time
import random
import numpy as np
import cv2
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from PIL import Image, ImageDraw, ImageFont

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts", "ttf")
INTER_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "build", "intermediate")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(INTER_DIR, exist_ok=True)

UPM = 1000
ASCENT = 780
DESCENT = -240

AUTHOR_URL = "https://github.com/Ascyfr"
REPO_URL = "https://github.com/Ascyfr/carl-sans"
LICENSE_URL = "https://github.com/Ascyfr/carl-sans/blob/main/LICENSE"
COPYRIGHT = ("Copyright (c) 2027 Ascy. Carl Sans is free to use, modify and embed - "
             "but you MUST credit Ascy as its creator.")
LICENSE_DESCRIPTION = (
    "Carl Sans Attribution License 1.0 (free, credit required). You may use, modify, embed and "
    "redistribute this font, including commercially and on websites, as long as you visibly credit "
    "Ascy as the creator of Carl Sans and link to " + REPO_URL + ". You may not sell the font files "
    "themselves, claim authorship, or remove this notice. Full terms: " + LICENSE_URL
)

# Helpers for smooth hand-drawn curves
def quad(p0, p1, p2, n=28):
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        pts.append((mt*mt*p0[0] + 2*mt*t*p1[0] + t*t*p2[0],
                    mt*mt*p0[1] + 2*mt*t*p1[1] + t*t*p2[1]))
    return pts

def cubic(p0, p1, p2, p3, n=36):
    pts = []
    for i in range(n + 1):
        t = i / n
        mt = 1 - t
        pts.append((mt**3*p0[0] + 3*mt**2*t*p1[0] + 3*mt*t**2*p2[0] + t**3*p3[0],
                    mt**3*p0[1] + 3*mt**2*t*p1[1] + 3*mt*t**2*p2[1] + t**3*p3[1]))
    return pts

def arc(cx, cy, rx, ry, a0_deg, a1_deg, n=48, rot_deg=0.0):
    pts = []
    rot = math.radians(rot_deg)
    cr, sr = math.cos(rot), math.sin(rot)
    for i in range(n + 1):
        a = math.radians(a0_deg + (a1_deg - a0_deg) * i / n)
        ex, ey = rx * math.cos(a), ry * math.sin(a)
        pts.append((cx + ex * cr - ey * sr, cy + ex * sr + ey * cr))
    return pts

def dot(cx, cy, r_scale=1.08):
    return ("dot", cx, cy, r_scale)

def transform_strokes(strokes, angle_deg=0.0, dx=0.0, dy=0.0, sx=1.0, sy=1.0, pivot=(260, 240)):
    rad = math.radians(angle_deg)
    ca, sa = math.cos(rad), math.sin(rad)
    px, py = pivot
    out = []
    for s in strokes:
        if isinstance(s, tuple) and s[0] == "dot":
            _, cx, cy, rs = s
            rx = (cx - px) * sx
            ry = (cy - py) * sy
            nx = px + rx * ca - ry * sa + dx
            ny = py + rx * sa + ry * ca + dy
            out.append(("dot", nx, ny, rs))
        else:
            ns = []
            for x, y in s:
                rx = (x - px) * sx
                ry = (y - py) * sy
                nx = px + rx * ca - ry * sa + dx
                ny = py + rx * sa + ry * ca + dy
                ns.append((nx, ny))
            out.append(ns)
    return out

def build_glyph_defs():
    g = {}
    g[" "] = (310, [])

    # --- UPPERCASE (chunky blunt-marker style, cap≈620, organic bounce/tilt) ---
    g["A"] = (615, [
        quad((95, 10), (205, 330), (315, 615)),
        quad((315, 615), (415, 325), (525, 15)),
        quad((175, 215), (315, 242), (455, 222)),
    ])
    g["B"] = (580, [
        quad((122, 12), (112, 315), (125, 618)),
        cubic((125, 618), (370, 642), (475, 555), (448, 428)),
        cubic((448, 428), (425, 342), (295, 328), (125, 332)),
        cubic((130, 332), (402, 338), (505, 222), (470, 100)),
        cubic((470, 100), (442, 0), (285, -8), (122, 12)),
    ])
    g["C"] = (580, [
        cubic((495, 505), (428, 635), (218, 645), (122, 502)),
        cubic((122, 502), (55, 392), (62, 188), (150, 72)),
        cubic((150, 72), (235, -28), (435, -18), (502, 110)),
    ])
    g["D"] = (600, [
        quad((122, 12), (114, 315), (124, 618)),
        cubic((124, 618), (345, 640), (502, 520), (498, 305)),
        cubic((498, 305), (492, 92), (332, -10), (122, 12)),
    ])
    g["E"] = (535, [
        quad((125, 14), (114, 315), (125, 618)),
        quad((125, 618), (292, 632), (442, 612)),
        quad((122, 330), (262, 348), (398, 332)),
        quad((125, 14), (295, 2), (452, 20)),
    ])
    g["F"] = (505, [
        quad((125, 10), (114, 318), (125, 618)),
        quad((125, 618), (292, 632), (438, 610)),
        quad((122, 335), (258, 352), (388, 335)),
    ])
    g["G"] = (625, [
        cubic((505, 518), (428, 638), (218, 642), (122, 498)),
        cubic((122, 498), (55, 388), (62, 185), (155, 70)),
        cubic((155, 70), (245, -35), (455, -15), (522, 125)),
        quad((522, 125), (528, 220), (520, 290)),
        quad((325, 290), (428, 300), (520, 290)),
    ])
    g["H"] = (590, [
        quad((122, 10), (112, 315), (124, 620)),
        quad((468, 12), (460, 315), (470, 620)),
        quad((122, 328), (295, 352), (468, 332)),
    ])
    g["I"] = (260, [
        quad((130, 10), (122, 315), (134, 620)),
    ])
    g["J"] = (455, [
        quad((348, 620), (358, 358), (344, 168)),
        cubic((344, 168), (330, 8), (172, -32), (82, 75)),
    ])
    g["K"] = (565, [
        quad((122, 10), (114, 315), (124, 620)),
        quad((455, 615), (290, 452), (124, 298)),
        quad((228, 395), (358, 198), (472, 12)),
    ])
    g["L"] = (490, [
        quad((125, 620), (112, 315), (128, 18)),
        quad((128, 18), (292, 4), (428, 24)),
    ])
    g["M"] = (715, [
        quad((105, 10), (116, 335), (135, 615)),
        quad((135, 615), (248, 412), (360, 250)),
        quad((360, 250), (472, 412), (585, 618)),
        quad((585, 618), (602, 330), (612, 10)),
    ])
    g["N"] = (590, [
        quad((118, 10), (112, 315), (125, 618)),
        quad((125, 618), (295, 318), (465, 12)),
        quad((465, 12), (474, 315), (468, 620)),
    ])
    g["O"] = (625, [
        arc(312, 312, 220, 305, 0, 360, n=48, rot_deg=-5),
    ])
    g["P"] = (555, [
        quad((122, 10), (112, 315), (125, 618)),
        cubic((125, 618), (365, 648), (482, 540), (460, 405)),
        cubic((460, 405), (438, 295), (288, 272), (122, 290)),
    ])
    g["Q"] = (640, [
        arc(312, 318, 220, 298, 0, 360, n=48, rot_deg=-5),
        quad((348, 182), (442, 82), (545, -25)),
    ])
    g["R"] = (575, [
        quad((122, 10), (112, 315), (125, 618)),
        cubic((125, 618), (365, 648), (475, 540), (450, 412)),
        cubic((450, 412), (428, 310), (285, 285), (122, 302)),
        quad((265, 298), (378, 162), (482, 12)),
    ])
    g["S"] = (545, [
        cubic((452, 522), (410, 635), (195, 645), (125, 528)),
        cubic((125, 528), (82, 432), (185, 362), (298, 325)),
        cubic((298, 325), (438, 280), (485, 188), (438, 82)),
        cubic((438, 82), (378, -28), (152, -20), (92, 88)),
    ])
    # Slightly tilted bouncy T matching "The" in video!
    g["T"] = (545, [
        quad((60, 608), (272, 628), (485, 620)),
        quad((272, 618), (262, 312), (278, 8)),
    ])
    g["U"] = (590, [
        quad((118, 618), (108, 382), (122, 208)),
        cubic((122, 208), (135, -18), (438, -22), (468, 202)),
        quad((468, 202), (478, 380), (470, 620)),
    ])
    g["V"] = (580, [
        quad((85, 618), (195, 305), (292, 14)),
        quad((292, 14), (392, 305), (498, 622)),
    ])
    # Bouncy, playful, slightly crooked W matching "What" in video!
    g["W"] = (745, [
        quad((82, 605), (128, 300), (192, 15)),
        quad((192, 15), (295, 245), (378, 415)),
        quad((378, 415), (462, 232), (545, 28)),
        quad((545, 28), (612, 318), (668, 628)),
    ])
    g["X"] = (565, [
        quad((102, 615), (282, 315), (465, 14)),
        quad((458, 618), (282, 315), (96, 12)),
    ])
    g["Y"] = (555, [
        quad((92, 618), (185, 445), (278, 290)),
        quad((458, 622), (368, 445), (278, 290)),
        quad((278, 290), (268, 145), (278, 10)),
    ])
    g["Z"] = (540, [
        quad((102, 615), (275, 628), (445, 612)),
        quad((445, 612), (270, 315), (102, 18)),
        quad((102, 18), (282, 6), (458, 22)),
    ])

    # --- LOWERCASE (chubby blunt marker, x_height≈465, subtle tilt/bounce) ---
    g["a"] = (555, [
        arc(258, 228, 188, 212, 28, 336, n=44, rot_deg=-6),
        quad((445, 440), (438, 222), (452, 12)),
    ])
    g["b"] = (560, [
        quad((118, 658), (108, 332), (120, 12)),
        arc(298, 232, 186, 215, 170, -170, n=44, rot_deg=-4),
    ])
    g["c"] = (490, [
        cubic((418, 382), (365, 472), (212, 478), (124, 378)),
        cubic((124, 378), (52, 288), (58, 118), (148, 35)),
        cubic((148, 35), (235, -28), (382, -10), (428, 90)),
    ])
    g["d"] = (560, [
        arc(258, 232, 186, 215, 15, 345, n=44, rot_deg=-4),
        quad((442, 658), (436, 332), (448, 12)),
    ])
    g["e"] = (535, [
        quad((82, 240), (260, 268), (448, 288)),
        cubic((448, 288), (452, 418), (338, 472), (222, 452)),
        cubic((222, 452), (98, 430), (48, 255), (102, 112)),
        cubic((102, 112), (158, -24), (358, -22), (435, 74)),
    ])
    g["f"] = (375, [
        cubic((325, 635), (255, 685), (168, 645), (165, 525)),
        quad((165, 525), (158, 265), (168, 12)),
        quad((62, 432), (195, 450), (315, 448)),
    ])
    g["g"] = (560, [
        arc(258, 238, 186, 212, 18, 342, n=44, rot_deg=-4),
        quad((445, 442), (448, 192), (435, -30)),
        cubic((435, -30), (420, -182), (242, -218), (118, -150)),
    ])
    g["h"] = (540, [
        quad((118, 658), (108, 332), (120, 12)),
        cubic((118, 315), (172, 470), (338, 472), (408, 378)),
        cubic((408, 378), (442, 325), (432, 152), (440, 12)),
    ])
    g["i"] = (240, [
        quad((122, 440), (116, 225), (126, 12)),
        dot(124, 608, 1.15),
    ])
    g["j"] = (275, [
        quad((168, 440), (172, 188), (160, -35)),
        cubic((160, -35), (148, -158), (70, -198), (18, -170)),
        dot(172, 608, 1.15),
    ])
    g["k"] = (495, [
        quad((118, 658), (108, 332), (120, 12)),
        quad((405, 442), (262, 322), (120, 218)),
        quad((198, 275), (318, 138), (422, 12)),
    ])
    g["l"] = (235, [
        quad((118, 658), (112, 332), (122, 12)),
    ])
    g["m"] = (775, [
        quad((108, 442), (100, 228), (112, 12)),
        cubic((110, 328), (168, 470), (308, 472), (370, 372)),
        cubic((370, 372), (392, 328), (386, 155), (390, 12)),
        cubic((390, 328), (445, 470), (590, 472), (650, 372)),
        cubic((650, 372), (672, 325), (665, 155), (670, 12)),
    ])
    g["n"] = (540, [
        quad((118, 442), (110, 228), (122, 12)),
        cubic((120, 322), (175, 470), (345, 472), (412, 375)),
        cubic((412, 375), (442, 325), (432, 155), (442, 12)),
    ])
    g["o"] = (550, [
        arc(275, 232, 198, 222, 0, 360, n=48, rot_deg=-5),
    ])
    g["p"] = (560, [
        quad((118, 442), (110, 118), (122, -185)),
        arc(298, 235, 186, 215, 170, -170, n=44, rot_deg=-4),
    ])
    g["q"] = (560, [
        arc(258, 235, 186, 215, 15, 345, n=44, rot_deg=-4),
        quad((445, 442), (438, 118), (448, -185)),
    ])
    g["r"] = (400, [
        quad((118, 442), (110, 228), (122, 12)),
        cubic((120, 298), (170, 442), (282, 472), (360, 432)),
    ])
    g["s"] = (470, [
        cubic((388, 382), (342, 470), (168, 476), (112, 380)),
        cubic((112, 380), (74, 308), (160, 258), (262, 228)),
        cubic((262, 228), (388, 188), (420, 120), (378, 48)),
        cubic((378, 48), (325, -30), (138, -24), (84, 54)),
    ])
    # Slightly tilted straight stick 't' with tilted crossbar (NO hook!)
    g["t"] = (395, [
        quad((190, 598), (186, 305), (202, 12)),
        quad((62, 432), (195, 452), (328, 458)),
    ])
    g["u"] = (535, [
        quad((112, 442), (104, 260), (116, 142)),
        cubic((116, 142), (128, -22), (358, -24), (422, 140)),
        quad((425, 442), (418, 228), (430, 12)),
    ])
    g["v"] = (495, [
        quad((78, 442), (168, 218), (248, 12)),
        quad((248, 12), (328, 218), (418, 446)),
    ])
    # Squat, bouncy, rounded 'w' matching "answer"!
    g["w"] = (690, [
        quad((75, 440), (132, 205), (192, 18)),
        quad((192, 18), (275, 178), (345, 298)),
        quad((345, 298), (418, 178), (498, 20)),
        quad((498, 20), (562, 210), (618, 446)),
    ])
    g["x"] = (500, [
        quad((90, 440), (250, 225), (408, 12)),
        quad((402, 445), (250, 225), (86, 10)),
    ])
    g["y"] = (510, [
        quad((82, 442), (168, 228), (250, 38)),
        quad((422, 445), (295, 120), (168, -172)),
    ])
    g["z"] = (475, [
        quad((82, 435), (238, 448), (388, 432)),
        quad((388, 432), (235, 218), (82, 18)),
        quad((82, 18), (245, 6), (398, 20)),
    ])

    # --- DIGITS ---
    g["0"] = (560, [arc(280, 312, 194, 305, 0, 360, n=48, rot_deg=-4)])
    g["1"] = (355, [
        quad((105, 515), (168, 572), (225, 620)),
        quad((225, 620), (218, 312), (228, 12)),
    ])
    g["2"] = (540, [
        cubic((102, 495), (145, 635), (395, 648), (432, 510)),
        cubic((432, 510), (462, 392), (295, 242), (98, 18)),
        quad((98, 18), (285, 8), (452, 24)),
    ])
    g["3"] = (535, [
        cubic((115, 530), (182, 635), (412, 642), (428, 508)),
        cubic((428, 508), (442, 405), (328, 338), (218, 328)),
        cubic((218, 328), (372, 335), (470, 245), (448, 120)),
        cubic((448, 120), (420, -18), (182, -32), (98, 78)),
    ])
    g["4"] = (550, [
        quad((388, 620), (238, 420), (88, 222)),
        quad((88, 222), (285, 232), (470, 225)),
        quad((388, 620), (378, 312), (388, 10)),
    ])
    g["5"] = (540, [
        quad((432, 618), (275, 628), (135, 610)),
        quad((135, 610), (122, 470), (114, 332)),
        cubic((114, 332), (208, 392), (418, 382), (452, 225)),
        cubic((452, 225), (480, 78), (318, -28), (114, 32)),
    ])
    g["6"] = (550, [
        cubic((408, 618), (238, 652), (102, 490), (92, 265)),
        cubic((92, 265), (86, 60), (218, -28), (358, 15)),
        cubic((358, 15), (485, 52), (472, 248), (372, 318)),
        cubic((372, 318), (270, 382), (135, 320), (98, 218)),
    ])
    g["7"] = (505, [
        quad((92, 615), (268, 628), (435, 612)),
        quad((435, 612), (312, 322), (195, 10)),
    ])
    g["8"] = (550, [
        cubic((278, 328), (122, 378), (114, 610), (285, 625)),
        cubic((285, 625), (452, 638), (445, 378), (278, 328)),
        cubic((278, 328), (90, 272), (72, 25), (275, -5)),
        cubic((275, -5), (482, -28), (475, 272), (278, 328)),
    ])
    # NORMAL, classic rounded '9' with a graceful curved tail!
    g["9"] = (545, [
        cubic((428, 418), (402, 598), (285, 645), (168, 595)),
        cubic((168, 595), (65, 550), (75, 328), (195, 275)),
        cubic((195, 275), (305, 228), (398, 305), (428, 418)),
        cubic((428, 418), (442, 228), (382, 58), (225, 12)),
    ])

    # --- PUNCTUATION & SYMBOLS ---
    g["."] = (225, [dot(112, 38, 1.15)])
    g[","] = (230, [
        dot(118, 44, 1.05),
        quad((125, 28), (120, -34), (82, -94)),
    ])
    g["!"] = (240, [
        quad((128, 620), (118, 392), (124, 195)),
        dot(122, 38, 1.15),
    ])
    g["?"] = (480, [
        cubic((90, 512), (118, 638), (350, 650), (392, 520)),
        cubic((392, 520), (420, 428), (312, 352), (242, 298)),
        quad((242, 298), (224, 255), (228, 195)),
        dot(228, 38, 1.15),
    ])
    g["'"] = (205, [quad((106, 625), (104, 545), (85, 475))])
    g["\u2019"] = (205, [quad((106, 625), (104, 545), (85, 475))])
    g["\u2018"] = (205, [quad((106, 625), (96, 545), (120, 475))])
    g['"'] = (348, [
        quad((102, 625), (100, 545), (82, 475)),
        quad((248, 625), (245, 545), (226, 475)),
    ])
    g["\u201c"] = g['"']
    g["\u201d"] = g['"']
    g["-"] = (405, [quad((88, 258), (202, 265), (318, 258))])
    g["\u2013"] = (525, [quad((78, 258), (262, 265), (446, 258))])
    g["\u2014"] = (705, [quad((74, 258), (352, 268), (630, 258))])
    g["\u2026"] = (570, [dot(110, 38, 1.1), dot(285, 38, 1.1), dot(460, 38, 1.1)])
    g["_"] = (495, [quad((68, -42), (248, -48), (428, -40))])
    g["+"] = (495, [
        quad((248, 458), (245, 292), (250, 125)),
        quad((90, 292), (248, 300), (405, 292)),
    ])
    g["="] = (495, [
        quad((90, 370), (248, 378), (405, 372)),
        quad((90, 204), (248, 212), (405, 206)),
    ])
    g["/"] = (405, [quad((332, 632), (202, 308), (78, -16))])
    g["\\"] = (405, [quad((78, 632), (202, 308), (332, -16))])
    g["("] = (320, [cubic((240, 648), (100, 468), (100, 160), (240, -40))])
    g[")"] = (320, [cubic((82, 648), (222, 468), (222, 160), (82, -40))])
    g["["] = (315, [
        quad((238, 638), (118, 642), (116, 632)),
        quad((116, 632), (110, 302), (116, -28)),
        quad((116, -28), (178, -30), (242, -26)),
    ])
    g["]"] = (315, [
        quad((78, 638), (198, 642), (200, 632)),
        quad((200, 632), (205, 302), (200, -28)),
        quad((200, -28), (138, -30), (74, -26)),
    ])
    g[":"] = (232, [dot(116, 362, 1.15), dot(116, 44, 1.15)])
    g[";"] = (238, [
        dot(118, 362, 1.15),
        dot(120, 46, 1.05),
        quad((126, 30), (122, -30), (84, -90)),
    ])
    g["*"] = (430, [
        quad((215, 578), (215, 462), (215, 345)),
        quad((100, 522), (215, 462), (330, 402)),
        quad((330, 522), (215, 462), (100, 402)),
    ])
    g["#"] = (578, [
        quad((230, 592), (198, 318), (168, 42)),
        quad((412, 592), (380, 318), (348, 42)),
        quad((94, 412), (295, 420), (495, 412)),
        quad((75, 215), (275, 222), (475, 215)),
    ])
    g["@"] = (690, [
        cubic((442, 340), (402, 422), (270, 422), (222, 318)),
        cubic((222, 318), (185, 228), (228, 118), (332, 122)),
        cubic((332, 122), (412, 128), (445, 220), (442, 340)),
        quad((445, 382), (428, 198), (448, 128)),
        cubic((448, 128), (485, 80), (600, 145), (590, 358)),
        cubic((590, 358), (580, 578), (365, 632), (195, 550)),
        cubic((195, 550), (36, 468), (48, 145), (182, 34)),
        cubic((182, 34), (288, -46), (460, -30), (545, 20)),
    ])
    g["%"] = (630, [
        arc(185, 498, 88, 98, 0, 360, n=32, rot_deg=-4),
        arc(452, 135, 88, 98, 0, 360, n=32, rot_deg=-4),
        quad((475, 595), (315, 312), (155, 30)),
    ])
    g["&"] = (555, [
        cubic((452, 10), (302, 172), (152, 330), (152, 480)),
        cubic((152, 480), (152, 602), (282, 640), (362, 570)),
        cubic((362, 570), (420, 518), (378, 420), (238, 318)),
        cubic((238, 318), (88, 210), (68, 78), (178, 18)),
        cubic((178, 18), (292, -40), (420, 68), (475, 218)),
    ])
    g["$"] = (530, [
        quad((268, 685), (262, 312), (270, -58)),
        cubic((425, 522), (388, 618), (185, 625), (124, 512)),
        cubic((124, 512), (84, 428), (175, 365), (272, 328)),
        cubic((272, 328), (405, 280), (450, 192), (405, 96)),
        cubic((405, 96), (350, -12), (150, -5), (98, 94)),
    ])
    g["<"] = (472, [
        quad((380, 498), (238, 388), (94, 285)),
        quad((94, 285), (238, 182), (380, 72)),
    ])
    g[">"] = (472, [
        quad((94, 498), (238, 388), (380, 285)),
        quad((380, 285), (238, 182), (94, 72)),
    ])
    g["^"] = (440, [quad((98, 460), (220, 622), (342, 460))])
    g["~"] = (515, [
        cubic((78, 275), (155, 385), (218, 358), (262, 288)),
        cubic((262, 288), (308, 218), (370, 190), (440, 302)),
    ])
    g["`"] = (258, [quad((98, 625), (155, 555), (188, 502))])
    g["|"] = (232, [quad((116, 680), (114, 288), (118, -120))])
    g["{"] = (340, [
        cubic((250, 648), (155, 648), (165, 498), (162, 382)),
        cubic((162, 382), (160, 332), (100, 305), (75, 302)),
        cubic((75, 302), (100, 300), (160, 272), (162, 222)),
        cubic((162, 222), (165, 108), (155, -40), (250, -40)),
    ])
    g["}"] = (340, [
        cubic((88, 648), (182, 648), (174, 498), (176, 382)),
        cubic((176, 382), (178, 332), (240, 305), (265, 302)),
        cubic((265, 302), (240, 300), (178, 272), (176, 222)),
        cubic((176, 222), (174, 108), (182, -40), (88, -40)),
    ])

    # Apply deterministic subtle organic tilt & baseline bounce per glyph!
    # This gives the unmistakable lively hand-written CarlGPT rhythm.
    rng = random.Random(42)
    bounced = {}
    for ch, (adv, strokes) in g.items():
        if not strokes or ch in (" ", "_", "-", "\u2013", "\u2014", "="):
            bounced[ch] = (adv, strokes)
            continue
        ang = rng.uniform(-3.6, 3.6)
        dy = rng.uniform(-12, 14)
        # Keep key matched characters tuned to the video's exact tilts
        overrides = {
            "W": (1.8, -6),
            "h": (-2.0, 4),
            "a": (2.2, 6),
            "t": (-3.0, -4),
            "i": (2.5, 4),
            "s": (-2.2, -5),
            "T": (1.8, 0),
            "e": (-1.5, 6),
            "n": (2.0, -4),
            "w": (-2.0, 6),
            "r": (2.5, -2),
            "9": (-1.5, 0),
            "6": (2.0, 4),
            "2": (-2.2, -2),
            "!": (2.8, 4),
            "?": (-1.5, 6),
        }
        if ch in overrides:
            ang, dy = overrides[ch]
        bounced[ch] = (adv, transform_strokes(strokes, angle_deg=ang, dy=dy, pivot=(adv * 0.5, 250)))
    return bounced

def strokes_to_ttglyph(strokes, stroke_radius, adv_width, scale=1.0):
    x_min, x_max = -110, max(adv_width + 160, 920)
    y_min, y_max = -280, 820
    w = int((x_max - x_min) * scale)
    h = int((y_max - y_min) * scale)

    img = np.zeros((h, w), dtype=np.uint8)
    r_px = max(2, int(round(stroke_radius * scale)))

    def to_px(x, y):
        return (int(round((x - x_min) * scale)), int(round((y_max - y) * scale)))

    for s in strokes:
        if isinstance(s, tuple) and s[0] == "dot":
            _, cx, cy, r_scale = s
            cv2.circle(img, to_px(cx, cy), int(round(r_px * r_scale)), 255, -1, lineType=cv2.LINE_AA)
        else:
            pts = np.array([to_px(x, y) for (x, y) in s], dtype=np.int32)
            cv2.polylines(img, [pts], False, 255, thickness=r_px * 2, lineType=cv2.LINE_AA)
            for p in pts[::3]:
                cv2.circle(img, (int(p[0]), int(p[1])), r_px, 255, -1, lineType=cv2.LINE_AA)
            cv2.circle(img, (int(pts[0][0]), int(pts[0][1])), r_px, 255, -1, lineType=cv2.LINE_AA)
            cv2.circle(img, (int(pts[-1][0]), int(pts[-1][1])), r_px, 255, -1, lineType=cv2.LINE_AA)

    img = cv2.GaussianBlur(img, (0, 0), sigmaX=max(1.2, 2.4 * scale), sigmaY=max(1.2, 2.4 * scale))
    _, mask = cv2.threshold(img, 127, 255, cv2.THRESH_BINARY)

    contours, hierarchy = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_NONE)
    pen = TTGlyphPen(None)

    if contours and hierarchy is not None:
        hierarchy = hierarchy[0]
        for idx, cnt in enumerate(contours):
            if cv2.contourArea(cnt) < 25 * scale * scale:
                continue
            approx = cv2.approxPolyDP(cnt, 1.5 * scale, True)
            pts_px = approx[:, 0, :].astype(float)
            if len(pts_px) < 4:
                continue
            pts = [(x_min + p[0] / scale, y_max - p[1] / scale) for p in pts_px]

            area = 0.0
            n = len(pts)
            for i in range(n):
                x1, y1 = pts[i]
                x2, y2 = pts[(i + 1) % n]
                area += (x1 * y2 - x2 * y1)
            is_hole = hierarchy[idx][3] != -1
            if (not is_hole and area > 0) or (is_hole and area < 0):
                pts.reverse()

            n = len(pts)
            mids = [((pts[i][0] + pts[(i + 1) % n][0]) * 0.5,
                     (pts[i][1] + pts[(i + 1) % n][1]) * 0.5) for i in range(n)]
            pen.moveTo((int(round(mids[-1][0])), int(round(mids[-1][1]))))
            for i in range(n):
                pen.qCurveTo((int(round(pts[i][0])), int(round(pts[i][1]))),
                             (int(round(mids[i][0])), int(round(mids[i][1]))))
            pen.closePath()
    return pen.glyph()

def build_font(family_name, style_name, stroke_radius, weight_class, filename, glyph_defs):
    fb = FontBuilder(UPM, isTTF=True)
    name_map = {}
    glyph_names = [".notdef"]
    cmap = {}
    for ch in glyph_defs.keys():
        if ch == " ":
            gn = "space"
        elif ch.isascii() and ch.isalnum():
            gn = ch
        else:
            gn = f"uni{ord(ch):04X}"
        name_map[ch] = gn
        glyph_names.append(gn)
        cmap[ord(ch)] = gn

    fb.setupGlyphOrder(glyph_names)
    fb.setupCharacterMap(cmap)

    glyf_dict = {}
    metrics = {}

    p = TTGlyphPen(None)
    p.moveTo((60, 0)); p.lineTo((60, 620)); p.lineTo((440, 620)); p.lineTo((440, 0)); p.closePath()
    p.moveTo((120, 60)); p.lineTo((380, 60)); p.lineTo((380, 560)); p.lineTo((120, 560)); p.closePath()
    glyf_dict[".notdef"] = p.glyph()
    metrics[".notdef"] = (500, 60)

    is_bold = weight_class >= 600
    for ch, (adv, strokes) in glyph_defs.items():
        gn = name_map[ch]
        if not strokes:
            glyf_dict[gn] = TTGlyphPen(None).glyph()
            metrics[gn] = (adv, 0)
        else:
            glyph = strokes_to_ttglyph(strokes, stroke_radius, adv, scale=1.0)
            glyph.recalcBounds(None)
            lsb = getattr(glyph, "xMin", 0) or 0
            extra = int((stroke_radius - 52) * 0.9)
            glyf_dict[gn] = glyph
            metrics[gn] = (adv + extra, lsb)

    fb.setupGlyf(glyf_dict)
    fb.setupHorizontalMetrics(metrics)
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=80)

    ps_name = f"{family_name.replace(' ', '')}-{style_name}"
    full_name = f"{family_name} {style_name}"
    fb.setupNameTable({
        "familyName": family_name,
        "styleName": style_name,
        "uniqueFontIdentifier": f"{ps_name};3.000;2027",
        "fullName": full_name,
        "psName": ps_name,
        "version": "Version 3.000",
        # ---- Credit / licence metadata (baked into every file we ship) ----
        "copyright": COPYRIGHT,
        "designer": "Ascy",
        "designerURL": AUTHOR_URL,
        "manufacturer": "Ascy",
        "vendorURL": REPO_URL,
        "description": "Carl Sans - a chunky, rounded, hand-drawn sans by Ascy.",
        "licenseDescription": LICENSE_DESCRIPTION,
        "licenseInfoURL": LICENSE_URL,
        "sampleText": "What can I help with? 6/2(1+2)? 9!",
    })
    fb.setupHead(unitsPerEm=UPM, macStyle=(1 if is_bold else 0))
    # Real build timestamps (the original build shipped a 1904-epoch head.created,
    # which is why fontTools warns about "timestamp seems very low").
    fb.font["head"].created = fb.font["head"].modified = int(time.time()) + 2082844800
    fb.font["head"].fontRevision = 3.000
    fb.setupOS2(
        sTypoAscender=ASCENT,
        sTypoDescender=DESCENT,
        sTypoLineGap=80,
        usWinAscent=ASCENT + 20,
        usWinDescent=abs(DESCENT) + 20,
        sxHeight=465,
        sCapHeight=620,
        usWeightClass=weight_class,
        fsSelection=(0x20 if is_bold else 0x40),
        fsType=0,  # installable embedding: free web/app embedding is the whole point
        achVendID="ASCY",
        usDefaultChar=0,
        usBreakChar=32,
    )
    fb.setupPost(italicAngle=0, isFixedPitch=False)

    out_path = os.path.join(OUTPUT_DIR, filename)
    fb.font.save(out_path)
    print(f"Saved {out_path} ({len(glyph_names)} glyphs)")
    return out_path

if __name__ == "__main__":
    defs = build_glyph_defs()
    build_font("Carl Sans", "Regular", stroke_radius=53, weight_class=400,
               filename="CarlSans-Regular.ttf", glyph_defs=defs)
    build_font("Carl Sans", "Bold", stroke_radius=65, weight_class=700,
               filename="CarlSans-Bold.ttf", glyph_defs=defs)

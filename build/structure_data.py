# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
META = dict(repo="drawing_lab_02", series="그리기 연구실 02 · 머리카락 편", short="머리카락 편", h1="구조 분해 — 완성된 머리에서 흐름을 꺼낸다",
 desc="완성 그림 6장에서 가르마, 묶은 점, 머리카락 흐름을 찾아 겹쳐 보고 다시 만듭니다.",
 lead="머리카락은 어딘가에서 시작해 어딘가로 흐릅니다. 완성 그림에서 시작점과 흐름을 먼저 찾으면, 가닥이 많아도 헷갈리지 않습니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 빨간 점은 가르마나 묶은 자리, 파란 선은 흐름입니다. 회색 타원은 머리카락 속 머리뼈입니다.",
 note="머리뼈는 머리카락에 가려 있어 얼굴의 크기로 짐작했습니다. 흐름은 큰 줄기만 골랐습니다.",
 key=[("con","가르마, 묶은 자리, 닿는 자리"),("fold","머리카락 흐름"),("ten","바깥 윤곽"),("add","새로 더할 부분"),("sun","빛이나 바람의 방향"),("out","머리뼈와 몸의 겉선")],
 guide_en="It is a hairstyle flow map: gray oval = skull, red dots = parting point, tie point or contact point, blue lines = direction the hair flows, orange line = outer silhouette of the hair, magenta = parts that must be emphasized, yellow arrow = light or wind direction, thin gray lines = body.",
 foot="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 흐름은 자동 추출이 아니라 그림을 보고 직접 짚었습니다.")
def d_(*p): return [("dot",q,"con",10) for q in p]
def fl(s): return ("고른 흐름 선",f"{sum(1 for x in s if x[0]=='path' and x[2]=='fold')}줄","")
h1=[("ell",314,195,98,136)]+P("ten","M310,60 C220,60 180,160 177,250 C180,310 195,345 240,357","M310,60 C430,40 490,180 495,255 C490,310 470,335 430,347")+P("fold","M323,85 C330,150 300,190 255,215","M318,82 C250,95 215,150 205,235","M325,85 C380,100 408,180 412,250","M192,250 C192,320 215,345 245,350","M476,240 C478,310 460,335 435,342","M445,200 C450,270 440,320 420,335")+P("out","M255,340 L245,390 L150,430 L120,620 M385,335 L400,385 L480,420 L500,620",w=3)+d_((323,83))
h2=[("ell",268,203,96,136)]+P("ten","M360,85 C400,40 450,90 455,220 C465,340 520,430 515,480 C505,560 480,590 430,608 C405,600 400,560 400,500 C375,350 365,250 368,110")+P("fold","M178,165 C220,110 300,78 355,88","M205,155 C250,118 310,95 357,95","M320,215 C325,170 345,130 360,102","M345,290 C388,240 390,150 368,105","M375,85 C450,130 435,300 470,420 C500,500 490,560 470,590","M370,95 C410,200 385,400 410,590","M373,90 C430,180 410,380 440,600")+P("out","M260,338 L265,360 L165,500 L180,640 L120,850 M345,330 L400,400 L370,640 L460,890",w=3)+d_((360,92))
h3=[("ell",300,220,108,165)]+P("ten","M295,47 C190,50 150,170 150,310 Q160,365 200,365 M295,47 C410,50 460,180 462,320")+P("fold","M300,88 C215,105 175,220 180,350","M300,88 C260,130 230,190 215,240","M300,88 C300,150 290,200 270,235","M302,88 C340,130 365,190 380,250","M304,88 C400,110 440,220 440,330","M428,350 L385,415 L428,445 L370,495 L418,525 L355,560 L398,590 L345,612 L385,640 L358,663","M358,668 C330,700 335,740 382,765")+P("out","M200,400 L110,450 L60,700 M420,420 L510,455 L535,720",w=3)+d_((300,88),(358,665))
h4=[("ell",308,125,54,73)]+P("fold","M262,130 C200,190 130,165 55,215","M262,160 C190,230 120,215 80,300","M255,115 C190,170 130,135 70,115","M360,150 C420,215 470,170 517,215","M360,170 C420,240 480,230 508,290","M360,135 C400,190 440,185 505,160","M345,190 C400,260 430,270 470,325","M270,190 C210,260 150,250 130,320")+P("out","M245,210 L200,260 L55,365 M365,210 L400,290 L530,395 M250,215 L250,345 L355,345 L370,215 M250,350 L48,560 Q300,700 552,575 L355,350 M290,620 L205,770 M350,640 L265,790",w=3)+[("line",[(35,480),(35,345)],"sun",7,"",True),("line",[(570,480),(570,345)],"sun",7,"",True)]+d_((305,52))
h4g=h4+P("add","M300,65 C280,80 270,85 255,70","M315,65 C335,80 345,85 362,72")
h5=[("ell",307,160,78,104)]+P("fold","M305,58 C240,75 220,140 222,230","M305,58 C290,100 275,120 262,140","M308,58 C320,100 325,120 330,140","M310,58 C375,75 395,150 390,240","M220,240 C205,320 180,350 170,400","M395,200 C410,300 465,400 500,540","M385,280 C400,380 440,440 485,545")+P("ten","M218,135 Q300,72 385,120",w=9)+P("out","M250,265 L150,350 L75,455 L180,585 M350,265 L440,350 L480,660",w=3)+[("line",[(440,10),(370,62)],"sun",7,"",True)]+d_((306,58))
h5g=[x for x in h5 if not(x[0]=="path" and x[2]=="ten")]+P("add","M215,140 Q300,72 388,125",w=16)
h6=[("ell",302,160,100,130)]+P("fold","M298,45 C200,60 180,180 185,300","M298,45 C250,90 225,150 230,220","M298,45 C320,90 360,130 390,150","M300,45 C400,60 430,170 428,310","M228,230 C240,310 285,350 300,420 L308,470","M240,240 C255,320 280,370 295,450","M160,480 C130,530 140,570 152,600")+P("out","M260,290 L190,310 L140,440 L105,840 M360,290 L430,320 L490,460 L520,830",w=3)+d_((298,45),(262,338))
h6g=h6+P("add","M212,250 C205,300 225,325 268,342 C300,360 305,430 300,500",w=6)
CL=", wearing a camel cardigan over a white blouse with a plaid bow";AP=", wearing a black dress with a white frilled apron and a gray bow";HD=", wearing a lavender hoodie and a white lab coat"
def hair(who,style): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style
ITEMS=[
dict(id="part",key="st02_part",img="ex1_1_moa_side_part",vb="130 20 400 600",name="옆 가르마 단발 모아 — 한 점에서 갈라진다",lead="가르마는 선처럼 보이지만, 흐름은 그 뒤쪽 한 점에서 시작합니다.",**{"from":("01_hair_frame.html","1부")},
 s=h1,n=[("머리 겉 너비 ÷ 머리뼈 너비",f"{(495-177)/196:.1f}배",""),("머리끝의 높이",f"턱보다 머리 길이의 {(357-333)/(333-60):.2f}배 아래",""),fl(h1)],
 pr=[("시작점","가르마를 한쪽으로 옮깁니다.","Origin: side parting slightly to the viewer's right of the crown, all hair flows from that point."),("흐름","앞머리를 비스듬히 넘깁니다.","Flow: bangs swept diagonally to the viewer's left, side hair falls straight down."),("끝","턱선에서 안으로 말립니다.","Ends: chin-length bob, the tips curl gently inward under the jaw.")],
 fix=("가르마 선이 앞머리에 숨어 보이지 않습니다.","The parting line is visible as a short clean line running back from the hairline."),
 to="시아에게 씌우기",who=hair(SIA,"jet-black chin-length bob with a side parting")+"; gray eyes"+AP,ref="sia_anime_base.png",why="긴 머리의 기준 그림을 넣어도 단발의 윤곽을 따르는지 봅니다."),
dict(id="pony",key="st02_pony",img="p2_sia_ponytail",name="포니테일 시아 — 모였다가 퍼진다",lead="모든 가닥이 묶은 점으로 모이고, 그 점에서 다시 퍼집니다.",**{"from":("02_hair_bundles.html","2부")},
 s=h2,n=[("꼬리 길이",f"머리 길이의 {(607-90)/(338-67):.1f}배","묶은 점에서 꼬리 끝까지입니다."),("묶은 점의 높이",f"정수리에서 {(92-67)/(338-67)*100:.0f}%","0%에 가까울수록 높게 묶은 머리입니다."),fl(h2)],
 pr=[("묶은 점","뒤통수 위쪽에 둡니다.","Tie point: high on the back of the head, hair pulled smoothly toward that single point."),("모이는 흐름","이마와 귀 옆에서 올라갑니다.","Flow in: strands from the forehead, temple and nape all converge at the tie point, tight against the skull."),("퍼지는 흐름","묶은 뒤 부풀었다 가늘어집니다.","Flow out: the tail rises a little, swells, then narrows toward the tip below the shoulder.")],
 fix=("뒷목에서 올라가는 가닥이 꼬리에 가려 거의 보이지 않습니다.","A few strands at the nape are clearly pulled upward to the tie point."),
 to="모아에게 씌우기",who=hair(MOA,"long ash-beige hair in one high ponytail, no headband")+"; amber eyes"+CL,ref="moa_anime_base.png",why="물결 머리가 묶은 점으로 팽팽하게 모이는지 봅니다."),
dict(id="braid",key="st02_braid",img="ex2_2_haru_braid_shoulder",name="땋은 머리 하루 — 지그재그 하나",lead="땋은 머리는 좌우로 번갈아 넘어가는 지그재그 선 하나로 잡을 수 있습니다.",**{"from":("02_hair_bundles.html","2부")},
 s=h3,n=[("땋은 길이",f"머리 길이의 {(665-350)/(385-47):.1f}배",""),("너비가 줄어드는 비율",f"{40/50:.1f}배","맨 위 마디와 맨 아래 마디의 너비를 견줬습니다."),("묶은 뒤 남은 끝",f"머리 길이의 {(765-665)/(385-47):.1f}배","")],
 pr=[("시작점","가운데에서 갈라집니다.","Origin: center parting, loose bangs over the forehead."),("땋은 선","화면 오른쪽 어깨 앞으로 내려옵니다.","Braid: one thick three-strand braid over the shoulder on the viewer's right, segments alternate left and right in a regular zigzag."),("끝","작은 끈으로 묶고 끝을 조금 남깁니다.","End: tied with a thin band, a short loose tuft below, segments get slightly smaller toward the end.")],
 fix=("위쪽 마디가 풀린 머리와 섞여 어디서 땋기 시작했는지 흐립니다.","The first braid segment starts clearly just below the ear."),
 to="시아에게 씌우기",who=hair(SIA,"jet-black hair with a center parting and one thick braid over the shoulder on the viewer's right")+"; gray eyes"+AP,ref="sia_anime_base.png",why="검은 머리에서도 마디가 하나씩 구별되는지 봅니다."),
dict(id="jump",key="st02_jump",img="ex4_1_sia_jump_down",name="뛰어내리는 시아 — 바람을 타는 끝",lead="뿌리는 머리에 붙어 있고, 끝으로 갈수록 크게 들립니다.",**{"from":("04_hair_motion.html","4부")},
 s=h4,g=h4g,n=[("머리카락이 퍼진 너비",f"머리 길이의 {(518-48)/(198-46):.1f}배",""),fl(h4),("새로 더할 부분","앞머리 2줄","")],
 pr=[("바람","아래에서 위로 붑니다.","Wind: air rushing upward from below as she drops down."),("흐름","옆으로 퍼지며 끝이 들립니다.","Flow: long hair spreads out to both sides, roots stay close to the head, tips lift the most and curl."),("구도","온몸을 담습니다.","Framing: full body in mid-air, arms spread for balance, skirt also lifted by the same wind but covering the thighs.")],
 fix=("뒷머리는 들렸는데 앞머리는 가만히 있습니다. 같은 바람을 받으면 함께 움직입니다.","The bangs are also blown up and apart, showing part of the forehead."),
 to="모아로 옮기기",who=MOA+", wearing a camel cardigan, long dark skirt and white frilled apron",ref="moa_anime_base.png",why="앞머리까지 같은 바람을 타는지 봅니다."),
dict(id="shine",key="st02_shine",img="p3_moa_shine_band",vb="50 0 480 720",name="윤기 띠 — 흐름을 가로지르는 빛",lead="윤기는 머리카락을 따라가지 않고, 머리의 둥근 면을 가로질러 띠로 놓입니다.",**{"from":("03_hair_color.html","3부")},
 s=h5,g=h5g,n=[("띠의 높이",f"정수리에서 {(100-55)/(262-55)*100:.0f}%","정수리가 0%, 턱끝이 100%입니다."),("띠의 방향","흐름과 거의 직각",""),("또렷함","약함","여러 조각으로 흩어져 있습니다.")],
 pr=[("빛","위에서 비춥니다.","Light: soft light from above."),("띠","정수리 아래를 한 줄로 감습니다.","Highlight: one bright curved band wraps around the head below the crown, crossing the hair flow at a right angle, with small zigzag edges."),("색","검은 머리 가운데만 밝습니다.","Color: glossy black hair, everything outside the band stays dark.")],
 fix=("띠가 잘게 흩어져 한 줄로 읽히지 않습니다.","The highlight band is continuous and clearly brighter than the rest of the hair."),
 to="시아로 옮기기",who=SIA+AP+", one hand on the hip",ref="sia_anime_base.png",why="구조도의 굵은 띠가 자연스러운 윤기로 바뀌는지, 물감 줄처럼 남는지 봅니다."),
dict(id="lean",key="st02_lean",img="p2_sia_shoulder_contact",name="어깨에 닿은 머리 — 닿은 자리에서 꺾인다",lead="긴 머리는 어깨에 닿는 순간 방향이 바뀝니다.",**{"from":("02_hair_bundles.html","2부")},
 s=h6,g=h6g,n=[("앞으로 넘어온 다발의 끝",f"턱보다 머리 길이의 {(470-288)/(288-20):.1f}배 아래",""),fl(h6),("새로 더할 부분","꺾이는 다발 1줄","")],
 pr=[("닿는 자리","화면 왼쪽 어깨에 얹힙니다.","Contact: a thick lock of hair rests on top of the shoulder on the viewer's left."),("꺾임","어깨에서 꺾여 가슴 앞으로 내려옵니다.","Bend: the lock changes direction at the shoulder, then falls down over the chest."),("나머지","뒷머리는 등 뒤로 곧게 떨어집니다.","Rest: the back hair falls straight behind the shoulders.")],
 fix=("다발이 어깨에 얹힌 느낌이 약하고 거의 곧게 흘러내립니다.","The lock clearly bulges and bends where it touches the shoulder, with a small shadow under it."),
 to="하루로 옮기기",who=HARU+HD,ref="haru_anime_base.png",why="굵은 자주색 선이 있는 자리에서 머리카락이 꺾이는지 봅니다."),
]
FR = {"part":"Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture.","jump":"Framing: full body, head to toe inside the frame."}
for _i in ITEMS: _i["fr"] = FR.get(_i["id"], "Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture.")
# 결과
RES = {
  'part': ('B', 'B는 단발의 바깥 윤곽과 안으로 말린 끝이 구조도와 잘 맞고, 가르마 선도 또렷합니다. 긴 머리의 기준 그림을 넣었는데도 단발로 바뀌었습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
  'braid': ('B', '땋은 머리가 화면 오른쪽 어깨 앞으로 내려오고, 마디가 하나씩 구별됩니다. 묶은 자리와 남은 끝의 길이도 구조도에 가깝습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
  'jump': ('=', '고친 문장이 통했습니다. 두 그림 모두 앞머리가 갈라져 이마가 드러났고, 머리끝이 크게 들렸습니다. 두 팔의 자리는 B가 구조도에 더 가깝습니다.'),
  'shine': ('B', '윤기가 한 줄로 이어졌습니다. 다만 하얀 띠가 너무 세서 머리띠를 두른 것처럼 보입니다. 띠의 자리도 구조도보다 조금 위입니다. 다음에는 굵기를 줄이고 ‘은은하게’를 더하는 편이 좋겠습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
  'lean': ('B', '화면 왼쪽 어깨에서 머리 다발이 바깥으로 불룩해졌다가 가슴 앞으로 떨어집니다. 원래 그림에서 약했던 꺾임이 분명해졌습니다. A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'),
}
for _i in ITEMS: _i["res"] = RES.get(_i["id"])
for _i in ITEMS:
    if _i["id"] in ['part', 'braid', 'jump', 'shine', 'lean']: _i["frb"] = False
for _i in ITEMS:
    if _i["id"] == "part": _i["fit"] = (60,333,317,40,480,312)
META["found"] = ['다섯 장을 먼저 견주어 보니', '머리카락은 구조도의 효과가 큰 편이었습니다. 윤곽, 묶은 자리, 꺾이는 자리는 문장으로 적기 까다로운데 선 하나로 전해졌습니다.', '강조하려고 굵게 그린 선은 결과에서도 강하게 나옵니다. 윤기 띠처럼 은은해야 하는 부분은 가늘게 그리는 편이 낫습니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']

# 보충 결과까지 넣은 정리
_T=' A는 요청문에 구도를 적지 않아 온몸이 나왔습니다. 구도 줄을 넣어 다시 만들고 있습니다.'
_N={'part': ('=', '구도 줄을 더해 다시 만든 A도 옆 가르마 단발로 바뀌었고, 길이도 비슷합니다.'), 'braid': ('=', '구도 줄을 더해 다시 만든 A도 같은 쪽 어깨로 땋은 머리가 내려옵니다.'), 'shine': ('=', '구도 줄을 더해 다시 만든 A도 하얀 띠가 세게 나와 문제는 같습니다.'), 'lean': ('B', '구도 줄을 더해 다시 만든 A는 화면 오른쪽 어깨에서 꺾여, 요청한 쪽과 반대로 나왔습니다.')}
_F={'pony': ('=', '두 그림 모두 물결이 펴지고 머리카락이 묶은 점으로 팽팽하게 모였습니다. 머리띠와 리본은 요청대로 사라졌습니다. 묶은 자리와 뒤로 늘어진 길이도 비슷합니다.')}
for _i in ITEMS:
    if _i["id"] in _N: _i["res"]=(_N[_i["id"]][0], _i["res"][1].replace(_T," "+_N[_i["id"]][1]))
    if _i["id"] in _F: _i["res"]=_F[_i["id"]]
    if _i.get("old"): _i["old"]=(_i["old"][0], _i["old"][1].replace("다시 만들고 있습니다","다시 만든 것이 위의 그림입니다"))
META["found"]=['여섯 장을 견주어 보니', '단발, 포니테일, 땋은 머리처럼 이름이 있는 머리 모양은 문장만으로도 잘 나왔습니다. 구조도가 없어도 되는 경우입니다.', '어깨에서 꺾이는 자리처럼 이름이 없는 모양은 구조도가 필요했습니다. 문장만 넣은 그림은 반대쪽 어깨에서 꺾였습니다.', '윤기 띠는 두 방법 모두 너무 세게 나왔습니다. 은은해야 하는 부분은 구조도에서도 가늘게, 문장에서도 약하게 적는 편이 낫습니다.', '한 문장에 한 번씩만 만들어 본 결과입니다. 다시 만들면 달라질 수 있습니다.']

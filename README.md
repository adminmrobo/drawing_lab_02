**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 그리기 연구실 02 · 머리카락 편 — 같은 얼굴, 다른 머리

연구실에 가발 상자가 도착했습니다. 하루·시아·모아·박사가 **가발로 변장**하며, 머리카락을 그리는 원리(이마 선·가르마·부피, 다발과 묶은 점, 흑백의 색과 윤기, 바람·늦게 따라오기·젖은 머리·감정)를 직접 움직이는 실험으로 익히고, AI 머리 문장·가림 영역·VFX 가이드 가닥으로 옮겨 봅니다.

**사이트:** https://adminmrobo.github.io/drawing_lab_02/
**앞 시리즈:** [구조 먼저 보는 캐릭터 그리기 연구실](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [옷장 편](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [기분 편](https://adminmrobo.github.io/drawing_lab_01/)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 등장인물과 변장
| 역할 | 캐릭터 |
|---|---|
| 모델 | 조수 하루(1부 짧은 단발 가발·4부 긴 웨이브 가발), 인턴1 시아(2부 자기 흑발 + 포니테일·말린·땋은 가발), 인턴2 모아(3부 금발·붉은·은발·흑발 가발), 5부는 셋 모두 |
| 손님 모델 | 박사(3부 흰머리 가발, 4부 쓸어 올린 앞머리·젖은 머리) |
| 화가 | 주판봇(바깥 윤곽부터·한 올씩 서두름), 초파리 연구원(머리 원형과 원리부터 의심) |
| 평가단 | X1 닮음(분홍 사이드 포니테일, 첫인상파) · X2 원리(베레모·청록 안경, 이마 선부터 따짐) · X3 자연스러움(고양이 귀 후드·노란 방울, 움직임에 예민) |
| 해설 | 박사 |

가발은 머리 모양만 바꿉니다. 얼굴·눈 색·옷·나이는 원래 캐릭터 그대로이며, 모두 20대 성인 연구원입니다(박사는 성인 남성).

## 구성
| 부 | 페이지 | 다루는 것 |
|---|---|---|
| 목차 | `index.html` | 세 줄 요약, 읽는 순서와 시간, 편 목록, 전체 흐름, 등장인물, 원리와 출처 |
| 1부 | `01_hair_frame.html` | 이마 선·가르마, 부피(실루엣 폭 = 머리 폭 + 2 × 두께), 길이와 끝 방향, 그리는 순서 |
| 2부 | `02_hair_bundles.html` | 다발(선 수 = 다발 × 속 선), 몸에 닿는 곳, 묶은 점, 말린 머리 원기둥(√(둘레² + 높이²))·땋은 머리 |
| 3부 | `03_hair_color.html` | 회색 농도(0.299R + 0.587G + 0.114B), 윤기 띠((빛 + 눈) ÷ 2), 밝은 머리, 검은 머리 윤기 비율 |
| 4부 | `04_hair_motion.html` | 바람(힘 ∝ 풍속²), 늦게 따라오기(거리 ÷ 빠르기 × 24장), 손과 물, 감정 과장 |
| 5부 | `05_ai_vfx.html` | 머리 문장 여덟 조각, 머리만 가려 다시 그리기, 가이드 가닥 × 채우기, 화풍별 다발 수 |
| 6부 | `06_failure_lab.html` | 진단 순서 + 머리카락 그림 실패 8종 + 머리 이름이 나이를 바꾸는 현상 |
| 7부 | `practice/index.html` | 실전 연습장: 미용실·바람 터널·머리 문장 공방·진단 데스크 |

1~6부 끝에는 **프롬프트로 직접 만들어 보기**와 **프롬프트 연습 문제**(부마다 2개, 상황·순서별 설명·연습 프롬프트·예상 결과·확인표·자주 나오는 실수)가 있습니다. 이 페이지 그림을 만드는 프롬프트(A)와 원리를 빼거나 바꾼 비교 문장(B), 결과 확인표, 참고 그림(`assets/refs/`) 내려받기를 담았습니다.

모든 실험은 외부 라이브러리 없이 동작하며, 그림 파일이 없어도 페이지가 완성 상태입니다.

## 그림
- 그림 37장(표지 8 + 본문 21 + 실패 8)은 Genspark로 만들어 반영했습니다(2026-11-24). 요청문: `docs/image_requests/` (저장 이름은 `checklist.csv`).
- 비교 그림(B 결과) 11장도 반영했습니다. 요청문: `docs/image_requests_make/`
- 연습 문제 예상 결과 그림 12장 요청문: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12장 모두 반영. 의도와 다르게 나온 6장은 1차 결과를 남기고 다시 시도 결과를 더했습니다(`docs/image_requests_ex_retry/`, 2차: `docs/image_requests_ex_retry2/`).
- 그림이 오면 `assets/img/{이름}.webp`로 넣고 `python3 build/build.py`, 표지는 `python3 build/make_og.py`까지 다시 돌립니다.
- 표지는 16비트 RPG풍 픽셀아트, 본문은 애니풍(3부 4단계는 흑백 만화풍, 5부 4단계만 네 화풍). 실사풍은 캐릭터를 코스프레한 가상의 성인 모델입니다.

## 원리와 출처
1~4부의 원리는 スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4장 특별편 「髪の描き方」 p.135~158을 참고했습니다. 수식·기법 출처(ITU-R BT.601, Marschner 외 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, 잠재 확산 모델 2022)는 각 페이지 바닥글에 있습니다.

## 빌드와 점검
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
작성 방침: `docs/WRITING_POLICY.md` · 페르소나 검사: `docs/persona_review.md`

글 · 안상선 ((주)M-Robo 대표) · [저자 소개](https://adminmrobo.github.io/who_am_i/who_am_i.html)
캐릭터 이름·설정·그림은 저작권자 안상선의 허락 없이 사용할 수 없습니다.

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="en"></a>

# Drawing Lab 02 · Hair Edition — Same face, different hair

A box of wigs has arrived at the lab. Haru, Sia, Moa, and the Doctor **disguise themselves with wigs** while learning the principles of drawing hair (hairline, part, and volume; bundles and tied points; grayscale color and shine; wind, delayed follow-through, wet hair, and emotion) through hands-on experiments, then carry them over to AI hair prompts, occlusion regions, and VFX guide strands.

**Site:** https://adminmrobo.github.io/drawing_lab_02/index.en.html
**Previous series:** [Structure-First Character Drawing Lab](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Wardrobe Edition](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Mood Edition](https://adminmrobo.github.io/drawing_lab_01/)

## Language

This series is available in the original Korean and six translated versions.

- How to choose: Pick from the 🌐 language selector at the top menu or the 🌐 banner at the bottom right. Your chosen language is remembered by the browser.
- Auto switch: On first visiting the Korean page, if the browser language is supported, you are moved to that language version. Opening a translated address opens it as is.
- Adding `?lang=en` at the end of the address opens that language directly.
- Language files are named in the form `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open directly |
|---|---|---|
| 한국어 | `index.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open directly](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Cast and disguises
| Role | Character |
|---|---|
| Model | Assistant Haru (Part 1 short bob wig, Part 4 long-wave wig), Intern 1 Sia (Part 2 own black hair + ponytail, curled, and braided wigs), Intern 2 Moa (Part 3 blonde, red, silver, and black wigs), all three in Part 5 |
| Guest model | Doctor (Part 3 white-hair wig, Part 4 swept-up bangs and wet hair) |
| Painters | AbaBot (starts from the outer silhouette, rushes strand by strand), Fruit Fly Researcher (doubts the head shape and principles first) |
| Reviewers | X1 likeness (pink side ponytail, first-impression type) · X2 principles (beret and teal glasses, checks the hairline first) · X3 naturalness (cat-ear hood and yellow bell, sensitive to movement) |
| Commentary | Doctor |

Wigs change only the hairstyle. Face, eye color, clothes, and age stay as the original characters, and all are adult researchers in their 20s (the Doctor is an adult man).

## Structure
| Part | Page | What it covers |
|---|---|---|
| Contents | `index.html` | Three-line summary, reading order and time, part list, overview, cast, principles and sources |
| Part 1 | `01_hair_frame.html` | Hairline and part, volume (silhouette width = head width + 2 × thickness), length and end direction, drawing order |
| Part 2 | `02_hair_bundles.html` | Bundles (line count = bundles × lines per bundle), where it touches the body, tied point, curled hair cylinders (√(circumference² + height²)) and braids |
| Part 3 | `03_hair_color.html` | Grayscale tone (0.299R + 0.587G + 0.114B), shine band ((light + eye) ÷ 2), light hair, dark hair shine ratio |
| Part 4 | `04_hair_motion.html` | Wind (force ∝ wind speed²), delayed follow-through (distance ÷ speed × 24 frames), hands and water, exaggerated emotion |
| Part 5 | `05_ai_vfx.html` | Eight hair-prompt pieces, redrawing only the hair under occlusion, guide strands × fill, strand counts by art style |
| Part 6 | `06_failure_lab.html` | Diagnosis order + 8 hair drawing failure types + hairstyle name changing age |
| Part 7 | `practice/index.html` | Practice bench: salon, wind tunnel, hair-prompt workshop, diagnosis desk |

Each of Parts 1–6 ends with **Build it yourself with a prompt** and **Prompt practice problems** (two per part, covering the situation, step-by-step explanation, practice prompt, expected result, check table, and common mistakes). It includes the prompt that makes this page's image (A), the comparison sentence with the principle removed or changed (B), the result check table, and a download link for the reference images (`assets/refs/`).

Every experiment runs without external libraries, and the page is complete even when the image files are missing.

## Figure
- All 37 images (8 cover + 21 body + 8 failure) have been generated with Genspark and applied (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- The 11 comparison images (B results) have also been applied. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`), all 12 applied. For the 6 images that did not come out as intended, the first results are kept and retry results were added (`docs/image_requests_ex_retry/`, second attempt: `docs/image_requests_ex_retry2/`).
- When the images arrive, place them as `assets/img/{name}.webp`, then rerun `python3 build/build.py`, and `python3 build/make_og.py` for the cover.
- The cover is 16-bit RPG-style pixel art; the body is anime-style (Part 3 Step 4 is black-and-white manga style, and only Part 5 Step 4 uses a different artist's style). The realistic-style images use a fictional adult model cosplaying the character.

## Principles and sources
The principles in Parts 1–4 draw on スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(Mynavi, 2015), Chapter 4 special feature 「髪の描き方」, pp. 135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are listed in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (CEO, M-Robo Inc.) · [About the author](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

---

<a id="zh"></a>

# 绘制实验室 02 · 头发篇 — 同一张脸，不同的头发

假发箱送到了实验室。Haru、Sena、Moa、博士用**假发变装**，通过直接动手的实验学习头发的绘制原理（额线·分发线·体积，束与扎束点，黑白的颜色与光泽，风、滞后、湿发与情绪），并把它们转换为 AI 发型句子、遮挡区域和 VFX 引导线。

**网站：** https://adminmrobo.github.io/drawing_lab_02/index.zh.html
**前作系列：** [先看结构的角色绘画实验室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣柜篇](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [心情篇](https://adminmrobo.github.io/drawing_lab_01/)

## 语言

本系列有韩语原版和 6 个外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框，或右下角的 🌐 横幅中选择。所选语言会被浏览器记住。
- 自动切换：首次进入韩语页面时，如果浏览器语言是支持的语言，会自动切换到对应语言版。直接打开译文地址时则保持不变。
- 在地址末尾加上 `?lang=en` 之类的参数，即可直接以该语言打开。
- 语言版文件格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 角色与变装
| 职责 | 角色 |
|---|---|
| 模特 | 助手 Haru（第 1 部短发假发、第 4 部长波浪假发），实习生 1 Sena（第 2 部自己的黑色直发 + 马尾·卷发·麻花辫假发），实习生 2 Moa（第 3 部金发·红发·银发·黑发假发），第 5 部三人全部 |
| 客串模特 | 博士（第 3 部白发假发，第 4 部拨上去的刘海·湿发） |
| 画家 | 算盘宝（先画外轮廓，一根一根着急画），果蝇研究员（先怀疑头的基本形状和原理） |
| 评审团 | X1 相似度（粉色侧马尾，第一印象派）· X2 原理（贝雷帽·青绿色眼镜，先看额线）· X3 自然感（猫耳卫衣·黄色铃铛，对动作敏感） |
| 讲解 | 博士 |

假发只改变发型。脸、瞳色、衣服和年龄都保持角色原样，全部是 20 多岁的成年研究员（博士是成年男性）。

## 结构
| 部 | 页面 | 内容 |
|---|---|---|
| 目录 | `index.html` | 三句话总结、阅读顺序与时间、篇目、整体流程、角色、原理与出处 |
| 第 1 部 | `01_hair_frame.html` | 额线·分发线、体积（轮廓宽度 = 头宽 + 2 × 厚度）、长度与末端方向、绘制顺序 |
| 第 2 部 | `02_hair_bundles.html` | 束（线数 = 束数 × 每束线数）、贴身处、扎束点、卷发圆柱（√(周长² + 高度²)）·麻花辫 |
| 第 3 部 | `03_hair_color.html` | 灰度（0.299R + 0.587G + 0.114B）、光泽带（(光 + 眼) ÷ 2）、亮发、深发的光泽比例 |
| 第 4 部 | `04_hair_motion.html` | 风（力 ∝ 风速²）、滞后（距离 ÷ 速度 × 24 帧）、手与水、情绪夸张 |
| 第 5 部 | `05_ai_vfx.html` | 头发句子的八个零件、只重绘头发的遮挡区域、引导线 × 填充、各画风的束数量 |
| 第 6 部 | `06_failure_lab.html` | 诊断顺序 + 头发绘制失败 8 类 + 发型名称让年龄变化的现象 |
| 第 7 部 | `practice/index.html` | 实战练习台：造型室·风洞·头发句子工坊·诊断台 |

第1至6部的末尾有**动手用提示词制作**和**提示词练习题**（每部2题，包括情境、分步说明、练习提示词、预期结果、核对表和常见错误）。本页包含生成本页插图的提示词（A）、去掉原理或改写后的对比句子（B）、结果核对表，以及参考图（`assets/refs/`）的下载。

所有实验都无需外部库即可运行，即使没有图片文件页面也能完整呈现。

## 图
- 37张图片（封面8张 + 正文21张 + 失败8张）已用 Genspark 制作并加入（2026-11-24）。请求文档：`docs/image_requests/`（保存名为 `checklist.csv`）。
- 对比图（B 结果）的11张图片也已加入。请求文档：`docs/image_requests_make/`
- 练习题预期结果图12张请求文档：`docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）——12张均已加入。其中6张结果与预期不符，保留了第一次的结果，并加入了重试结果（`docs/image_requests_ex_retry/`，第二次：`docs/image_requests_ex_retry2/`）。
- 图片就绪后，请将其放入 `assets/img/{名称}.webp`，然后重新运行 `python3 build/build.py`，封面图还需运行 `python3 build/make_og.py`。
- 封面为16位RPG风格像素画，正文为动漫风（第3部第4阶段为黑白漫画风，仅第5部第4阶段为作者本人画风）。写实风格是穿着角色服装的虚构成人模特。

## 原理与出处
第1至4部的原理参考了スタジオ・ハードデラックス《デジタルツールで描く！感情があふれ出るキャラの表情の描き方》（マイナビ，2015）第4章特别篇「髪の描き方」第135–158页。公式与技法出处（ITU-R BT.601、Marschner等 2003、Kajiya·Kay 1989、Jakobsen 2001、RePaint 2022、潜在扩散模型 2022）见各页页脚。

## 构建与检查
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
写作方针：`docs/WRITING_POLICY.md` · 角色检查：`docs/persona_review.md`

文字 · 安相善（M-Robo 公司 CEO）· [作者简介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
角色名称、设定与插图未经版权所有者安相善许可不得使用。

---

<a id="ja"></a>

# 描画研究室02・髪編 — 同じ顔、違う髪

研究室にかつらの箱が届きました。ハル・シア・モア・博士が**かつらで変装**しながら、髪を描く原理（額の線・分け目・体積、束と結んだ点、白黒の色と艶、風・遅れてついてくる・濡れた髪・感情）を実際に動かす実験で学び、AIの髪の文章・隠れ領域・VFXのガイド毛へ移します。

**サイト:** https://adminmrobo.github.io/drawing_lab_02/index.ja.html
**前のシリーズ:** [構造から見るキャラクター描画研究室](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [衣装部屋編](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [気分編](https://adminmrobo.github.io/drawing_lab_01/)

## 言語

このシリーズは韓国語の原本と外国語版 6 言語で見られます。

- 選び方：画面上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切替：韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合、その言語版へ移ります。翻訳版のアドレスから入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## 登場人物と変装
| 役割 | キャラクター |
|---|---|
| モデル | 助手のハル（1部 短いボブのかつら・4部 長いウェーブのかつら）、インターン1 シア（2部 自分の黒髪＋ポニーテール・カール・編み込みのかつら）、インターン2 モア（3部 金髪・赤毛・銀髪・黒髪のかつら）、5部は三人とも |
| お客さんモデル | 博士（3部 白髪のかつら、4部 かき上げた前髪・濡れた髪） |
| 画家 | アバボット（外側の輪郭から・一本ずつ急ぐ）、ショウジョウバエ研究員（髪の丸い形と原理から疑う） |
| 評価団 | X1 似ているか（ピンクのサイドポニーテール、第一印象派） · X2 原理（ベレー帽・青緑の眼鏡、額の線から確かめる） · X3 自然さ（猫耳フード・黄色い鈴、動きに敏感） |
| 解説 | 博士 |

かつらは髪型だけを変えます。顔・目の色・服・年齢は元のキャラクターのままで、全員 20 代の成人の研究員です（博士は成人男性）。

## 構成
| 部 | ページ | 扱うこと |
|---|---|---|
| 目次 | `index.html` | 三行要約、読む順番と時間、編の一覧、全体の流れ、登場人物、原理と出典 |
| 1部 | `01_hair_frame.html` | 額の線・分け目、体積（シルエット幅 = 頭の幅 + 2 × 厚さ）、長さと毛先の向き、描く順番 |
| 2部 | `02_hair_bundles.html` | 束（線の本数 = 束 × 中の線）、体に触れるところ、結んだ点、カールした髪の円柱（√(周囲² + 高さ²)）・編み込み |
| 3部 | `03_hair_color.html` | 灰色の濃さ（0.299R + 0.587G + 0.114B）、艶の帯（(光 + 目) ÷ 2）、明るい髪、黒い髪の艶の割合 |
| 4部 | `04_hair_motion.html` | 風（力 ∝ 風速²）、遅れてついてくる（距離 ÷ 速さ × 24 コマ）、手と水、感情の誇張 |
| 5部 | `05_ai_vfx.html` | 髪の文章の八つのパーツ、髪だけ隠して描き直す、ガイド毛 × 埋める、画風ごとの束の数 |
| 6部 | `06_failure_lab.html` | 診断の順番 + 髪の絵の失敗 8 種 + 髪の名前が年齢を変える現象 |
| 7部 | `practice/index.html` | 実践練習場：美容室・風のトンネル・髪の文章工房・診断デスク |

第1〜6部の終わりには、**プロンプトで実際に作ってみる**と**プロンプト練習問題**（部ごとに2問。状況・手順ごとの説明・練習プロンプト・予想結果・確認表・よくある失敗を含む）があります。このページの絵を作るプロンプト(A)、原理を取り除いたり変えたりした比較文(B)、結果の確認表、参考画像(`assets/refs/`)のダウンロードを載せています。

すべての実験は外部ライブラリなしで動作し、画像ファイルがなくてもページは完成した状態です。

## 図
- 画像37枚（表紙8＋本文21＋失敗8）はGensparkで作成して反映しました（2026-11-24）。依頼文: `docs/image_requests/`（保存名は `checklist.csv`）。
- 比較画像（Bの結果）11枚も反映しました。依頼文: `docs/image_requests_make/`
- 練習問題の予想結果画像12枚の依頼文: `docs/image_requests_ex/`（`python3 build/make_requests_ex.py`）— 12枚すべて反映済み。意図と違う結果になった6枚は1回目の結果を残し、やり直しの結果を追加しました（`docs/image_requests_ex_retry/`、2回目: `docs/image_requests_ex_retry2/`）。
- 画像が届いたら `assets/img/{名前}.webp` に入れ、`python3 build/build.py`、表紙は `python3 build/make_og.py` まで再実行してください。
- 表紙は16ビットRPG風のピクセルアート、本文はアニメ風（3部4段階は白黒の漫画風、5部4段階だけ別の画風）。実写風はキャラクターをコスプレした架空の成人モデルです。

## 原理と出典
1〜4部の原理は、スタジオ・ハードデラックス『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 第4章特別編「髪の描き方」p.135〜158を参考にしました。数式や手法の出典（ITU-R BT.601、Marschnerほか2003、Kajiya・Kay 1989、Jakobsen 2001、RePaint 2022、潜在拡散モデル2022）は各ページの末尾にあります。

## ビルドと点検
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
執筆方針: `docs/WRITING_POLICY.md` · ペルソナ検査: `docs/persona_review.md`

文・安相善（(株)M-Robo 代表）· [著者紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html)
キャラクターの名前・設定・絵は著作権者の安相善の許可なく使用できません。

---

<a id="uz"></a>

# Chizish laboratoriyasi 02 · Soch qismi — Bir yuz, boshqa soch

Laboratoriyaga parik qutisi keldi. Haru, Sia, Moa va doktor **parik bilan niqob oladi** va soch chizish tamoyilini (peshona chizig‘i, ayiruv, hajm, to‘plam va bog‘lam nuqtasi, qora-oq rang va yorqinlik tasmasi, shamol, kechikib ergashish, ho‘l soch, his-tuyg‘u) bevosita harakatli tajribalar orqali o‘rganasiz, so‘ng AI soch jumlasi, to‘sish sohasi va VFX yo‘riqnoma chiziqlariga o‘tkazasiz.

**Sayt:** https://adminmrobo.github.io/drawing_lab_02/index.uz.html
**Oldingi seriya:** [Tuzilishni avval ko‘radigan qahramon chizish laboratoriyasi](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Kiyim javoni qismi](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Kayfiyat qismi](https://adminmrobo.github.io/drawing_lab_01/)

## Til

Bu seriya koreys asl nusxasi va 6 ta chet el tilida ko‘riladi.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash ro‘yxatidan yoki o‘ng pastdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreys sahifasiga birinchi kirganingizda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, shu tildagi sahifaga o‘tiladi. Tarjima manzili bilan kirsangiz, o‘sha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda darhol ochiladi.
- Tarjima fayli `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ko‘rish |
|---|---|---|
| 한국어 | `index.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ko‘rish](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Qahramonlar va niqoblar
| Rol | Qahramon |
|---|---|
| Model | Yordamchi Haru (1-qism qisqa bob parik, 4-qism uzun to‘lqinli parik), stajyor 1 Sia (2-qism o‘z qora sochi + dum, jingalak, o‘rilgan parik), stajyor 2 Moa (3-qism oltin, qizil, kumush, qora parik), 5-qismda uchalasi ham |
| Mehmon model | Doktor (3-qism oq parik, 4-qism orqaga taralgan peshona, ho‘l soch) |
| Rassomlar | AbaBot (tashqi konturdan, tolama-tola shoshilib), Meva pashshasi tadqiqotchisi (soch doirasi va tamoyilidan shubhalanadi) |
| Baholovchilar | X1 o‘xshashlik (pushti yon dum, birinchi taassurot) · X2 tamoyil (bere, ko‘zoynak, peshonadan boshlaydi) · X3 tabiiylik (mushuk quloqli kapyushon, harakatga sezgir) |
| Sharh | Doktor |

Parik faqat soch shaklini o‘zgartiradi. Yuz, ko‘z rangi, kiyim va yosh asl qahramonniki bo‘lib qoladi, barchasi 20 yoshli katta yoshdagi tadqiqotchilar (doktor — katta yoshli erkak).

## Tarkib
| Qism | Sahifa | Nima haqida |
|---|---|---|
| Mundarija | `index.html` | Uch qatorli xulosa, o‘qish tartibi va vaqt, qismlar ro‘yxati, umumiy oqim, qahramonlar, tamoyil va manbalar |
| 1-qism | `01_hair_frame.html` | Peshona chizig‘i va ayiruv, hajm (siluet kengligi = bosh kengligi + 2 × qalinlik), uzunlik va uchlar yo‘nalishi, chizish tartibi |
| 2-qism | `02_hair_bundles.html` | To‘plam (chiziq soni = to‘plam × ichki chiziq), tanaga tegadigan joy, bog‘lam nuqtasi, jingalak soch silindri (√(aylana² + balandlik²)) va o‘rilgan soch |
| 3-qism | `03_hair_color.html` | Kulrang darajasi (0.299R + 0.587G + 0.114B), yorqinlik tasmasi ((yorug‘lik + ko‘z) ÷ 2), oq soch, qora soch yorqinlik nisbati |
| 4-qism | `04_hair_motion.html` | Shamol (kuch ∝ tezlik²), kechikib ergashish (masofa ÷ tezlik × 24 kadr), qo‘l va suv, his-tuyg‘uning bo‘rttirilishi |
| 5-qism | `05_ai_vfx.html` | Soch jumlasining sakkiz bo‘lagi, faqat sochni qayta chizish, yo‘riqnoma chiziqlari × to‘ldirish, uslub bo‘yicha to‘plam soni |
| 6-qism | `06_failure_lab.html` | Tashxis tartibi + soch rasmidagi 8 xil xato + ism yoshni o‘zgartirishi hodisasi |
| 7-qism | `practice/index.html` | Mashq maydoni: sartaroshxona·shamol tunneli·soch jumla ustaxonasi·tashxis stoli |

Bölim 1–6 oxirida **Promptni oʻzingiz bajarib koʻring** va **Prompt mashqlari** (har bo‘limda 2 tadan: vaziyat, bosqichma-bosqich izoh, mashq prompti, kutilgan natija, tekshirish jadvali, tez-tez uchraydigan xatolar) bor. Bu sahifadagi rasmni yaratadigan prompt (A), qoidani olib tashlagan yoki oʻzgartirgan taqqoslash matni (B), natijalar jadvali va malumot rasmlari (`assets/refs/`) yuklab olish bu yerda.

Barcha tajribalar tashqi kutubxonasiz ishlaydi, rasm fayllari boʻlmasa ham sahifa toʻliq.

## Rasm
- 37 ta rasm (muqova 8 + asosiy matn 21 + xato 8) Genspark orqali yaratilib joylashtirildi (2026-11-24). Soʻrov matnlari: `docs/image_requests/` (saqlash nomi `checklist.csv`).
- Taqqoslash rasmlari (B natijasi) 11 ta ham joylashtirildi. Soʻrov matnlari: `docs/image_requests_make/`
- Mashq kutilgan natija rasmlari 12 ta soʻrovi: `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — 12 tasi ham joylashtirildi. Kutilganidek chiqmagan 6 tasida birinchi natija saqlandi va qayta urinish natijalari qoʻshildi (`docs/image_requests_ex_retry/`, 2-bosqich: `docs/image_requests_ex_retry2/`).
- Rasmlar tayyor boʻlsa, `assets/img/{nom}.webp` sifatida joylashtiring va `python3 build/build.py`, muqova uchun `python3 build/make_og.py` ni qayta ishga tushiring.
- Muqova 16-bitli RPG uslubidagi piksel-art, asosiy matn anime uslubida (3-bo‘lim 4-bosqich qora-oq komiks uslubida, faqat 5-bo‘lim 4-bosqich esa turli uslubda). Realistik uslub — qahramon kostyumini kiygan xayoliy katta yoshli model.

## Tamoyillar va manbalar
1–4-bo‘limlardagi tamoyillar uchun スタジオ・ハードデラックス 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015) 4-bob, maxsus qism 「髪の描き方」 p.135~158 manbasidan foydalanildi. Formulalar va usullar manbalari (ITU-R BT.601, Marschner va boshqalar 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion model 2022) har bir sahifa pastki qismida.

## Yigʻish va tekshiruv
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Yozish tamoyillari: `docs/WRITING_POLICY.md` · Persona tekshiruvi: `docs/persona_review.md`

Matn — Ahn Sangsun (M-Robo kompaniyasi rahbari) · [Muallif haqida](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Qahramon nomlari, sozlamalari va rasmlari mualliflik huquqi egasi Ahn Sangsunning ruxsatisiz ishlatilishi mumkin emas.

---

<a id="ru"></a>

# Лаборатория рисования 02 · Часть о волосах — то же лицо, другая причёска

В лабораторию прибыла коробка с париками. Хару, Сия, Моа и Доктор **переодеваются в парики** — учимся принципам рисования волос (линия лба, пробор и объём, пряди и узел, цвет и блеск в чёрно-белом, ветер, отставание и мокрые волосы, эмоции) через опыты и переносим в текст для ИИ, зоны перекрытия и направляющие VFX.

**Сайт:** https://adminmrobo.github.io/drawing_lab_02/index.ru.html
**Предыдущие серии:** [Лаборатория рисования персонажей по структуре](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Шкаф с одеждой](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Часть о настроении](https://adminmrobo.github.io/drawing_lab_01/)

## Язык

Эта серия доступна в оригинале на корейском и в шести переводах.

- Как выбрать: в верхнем меню откройте список 🌐 языков или нажмите баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, откроется перевод. Адрес перевода открывается как есть.
- Можно добавить `?lang=en` в конец адреса, чтобы сразу открыть язык.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Язык | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Персонажи и переодевания
| Роль | Персонаж |
|---|---|
| Модель | Ассистент Хару (часть 1 короткое каре, часть 4 длинные волны), стажёр 1 Сия (часть 2 своя тёмная прямая + хвост, завитые, заплетённые парики), стажёр 2 Моа (часть 3 блонд, рыжие, серебряные, чёрные парики), часть 5 — все трое |
| Гость-модель | Доктор (часть 3 белый парик, часть 4 зачёсанная чёлка и мокрые волосы) |
| Художники | АбаБот (внешний контур, спешит прядь за прядью), Исследователь-дрозофила (сомневается в круге головы и принципах) |
| Жюри | X1 сходство (розовый боковой хвост, первое впечатление) · X2 принципы (берет и очки, проверяет линию лба) · X3 естественность (худи с ушками, колокольчик, чувствителен к движению) |
| Объяснения | Доктор |

Парик меняет только причёску. Лицо, цвет глаз, одежда и возраст — как у исходного персонажа, все — взрослые исследователи 20-х годов (Доктор — взрослый мужчина).

## Состав
| Часть | Страница | Что разбирается |
|---|---|---|
| Оглавление | `index.html` | Итоги в трёх строках, порядок чтения и время, список частей, общий ход, персонажи, принципы и источники |
| Часть 1 | `01_hair_frame.html` | Линия лба и пробор, объём (ширина силуэта = ширина головы + 2 × толщина), длина и направление кончиков, порядок рисования |
| Часть 2 | `02_hair_bundles.html` | Пряди (число линий = число прядей × линии внутри), места касания тела, узел, цилиндр завитых волос (√(окружность² + высота²)) и заплетённые волосы |
| Часть 3 | `03_hair_color.html` | Серые оттенки (0.299R + 0.587G + 0.114B), полоса блеска ((свет + глаз) ÷ 2), светлые волосы, доля блеска у тёмных волос |
| Часть 4 | `04_hair_motion.html` | Ветер (сила ∝ скорость²), отставание (расстояние ÷ скорость × 24 кадра), руки и вода, преувеличение эмоций |
| Часть 5 | `05_ai_vfx.html` | Восемь фрагментов текста для причёски, перерисовка только волос, направляющие пряди × заполнение, число прядей по стилю |
| Часть 6 | `06_failure_lab.html` | Порядок диагностики + 8 ошибок при рисовании волос + причёска меняет возраст |
| Часть 7 | `practice/index.html` | Практикум: салон · ветровая труба · мастерская текста · диагностический стол |

В конце разделов 1–6 есть «Попробуйте сами: промпт» и «Задачи-упражнения на промпты» (по два на раздел: ситуация, пошаговое объяснение, учебный промпт, ожидаемый результат, таблица проверки и частые ошибки). На этой странице — промпт для создания картинки (A), сравнительные формулировки без принципа или с его изменением (B), таблица проверки результатов и загрузка опорных изображений (`assets/refs/`).

Все эксперименты работают без внешних библиотек, и страница полностью готова даже без файлов изображений.

## Рисунок
- 37 изображений (обложка 8 + основной текст 21 + неудачные 8) созданы в Genspark и добавлены (2026-11-24). Текст запроса: `docs/image_requests/` (имя файла сохранения: `checklist.csv`).
- 11 сравнительных изображений (результаты B) тоже добавлены. Текст запроса: `docs/image_requests_make/`.
- 12 изображений ожидаемых результатов упражнений: текст запроса `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — все 12 добавлены. Шесть, которые получились не так, как задумано, сохранены в первом результате, а результаты повторной попытки добавлены отдельно (`docs/image_requests_ex_retry/`, вторая попытка: `docs/image_requests_ex_retry2/`).
- Когда изображения готовы, положите их в `assets/img/{имя}.webp`, затем выполните `python3 build/build.py` и для обложки `python3 build/make_og.py`.
- Обложка — пиксель-арт в стиле 16-битной RPG, основной текст — в аниме-стиле (в шаге 4 раздела 3 — чёрно-белый манга-стиль, только в шаге 4 раздела 5 — в моей манере рисования). Реалистичный стиль — это вымышленная взрослая модель в косплее персонажа.

## Принципы и источники
Принципы разделов 1–4 основаны на главе 4 «Специальный выпуск: как рисовать волосы» (стр. 135–158) книги スタジオ・ハードデラックス «デジタルツールで描く！感情があふれ出るキャラの表情の描き方» (Mynavi, 2015). Источники формул и приёмов (ITU-R BT.601, Marschner et al. 2003, Kajiya·Kay 1989, Jakobsen 2001, RePaint 2022, модели латентной диффузии 2022) указаны в нижнем колонтитуле каждой страницы.

## Сборка и проверка
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Принципы написания: `docs/WRITING_POLICY.md` · Проверка персонажей: `docs/persona_review.md`

Текст · Ан Сансун (генеральный директор M-Robo) · [Об авторе](https://adminmrobo.github.io/who_am_i/who_am_i.html)
Имена персонажей, их настройки и изображения не могут использоваться без разрешения правообладателя Ан Сансуна.

---

<a id="vi"></a>

# Phòng thực hành vẽ 02 · Phần Tóc — Cùng gương mặt, khác mái tóc

Hộp tóc giả đã đến phòng nghiên cứu. Haru, Sia, Moa và Tiến sĩ **hóa trang bằng tóc giả**, và qua thí nghiệm bạn học nguyên lý vẽ tóc (đường trán·ngôi rẽ·thể tích, bó và điểm buộc, màu và độ bóng đen trắng, gió·tóc đuổi chậm·tóc ướt·cảm xúc), rồi chuyển sang câu tóc AI, vùng che và sợi dẫn VFX.

**Trang web:** https://adminmrobo.github.io/drawing_lab_02/index.vi.html
**Loạt trước:** [Phòng vẽ nhân vật từ cấu trúc](https://adminmrobo.github.io/adminmrobo-structure_first_drawing_lab/) · [Phần tủ quần áo](https://adminmrobo.github.io/structure_first_drawing_lab_01/) · [Phần tâm trạng](https://adminmrobo.github.io/drawing_lab_01/)

## Ngôn ngữ

Loạt này có bản gốc tiếng Hàn và sáu bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 ngôn ngữ trên thanh menu hoặc banner 🌐 phía dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự động chuyển: khi vào trang tiếng Hàn lần đầu, nếu ngôn ngữ trình duyệt được hỗ trợ sẽ chuyển sang bản ngôn ngữ đó. Nếu mở địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay ngôn ngữ đó.
- Tên tệp bản ngoại ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/drawing_lab_02/index.vi.html) |
<!-- /i18n:langtable -->

## Nhân vật và hóa trang
| Vai trò | Nhân vật |
|---|---|
| Người mẫu | Trợ lý Haru (Phần 1 bob, Phần 4 sóng dài), thực tập 1 Sia (Phần 2 tóc đen của mình + đuôi ngựa·tóc xoăn·tết), thực tập 2 Moa (Phần 3 tóc vàng·đỏ·bạc·đen), Phần 5 cả ba |
| Người mẫu khách | Tiến sĩ (Phần 3 tóc bạc, Phần 4 mái vuốt ra sau·tóc ướt) |
| Họa sĩ | AbaBot (từ đường bao ngoài·vội vàng từng sợi), Nhà nghiên cứu Ruồi giấm (nghi ngờ hình tròn đầu và nguyên lý) |
| Ban đánh giá | X1 giống nhau (đuôi ngựa hồng, người có ấn tượng đầu tiên) · X2 nguyên lý (mũ nồi·kính xanh ngọc, xét từ đường trán) · X3 tự nhiên (mũ trùm tai mèo·chuông vàng, nhạy với chuyển động) |
| Giải thích | Tiến sĩ |

Tóc giả chỉ đổi kiểu tóc. Gương mặt, màu mắt, quần áo và tuổi vẫn như nhân vật gốc, và tất cả đều là nhà nghiên cứu 20 tuổi (Tiến sĩ là nam giới trưởng thành).

## Cấu trúc
| Phần | Trang | Nội dung |
|---|---|---|
| Mục lục | `index.html` | Tóm tắt ba dòng, thứ tự đọc và thời gian, danh sách phần, toàn bộ luồng, nhân vật, nguyên lý và nguồn |
| Phần 1 | `01_hair_frame.html` | Đường trán và ngôi rẽ, thể tích (chiều rộng hình = chiều rộng đầu + 2 × độ dày), độ dài và hướng đuôi, thứ tự vẽ |
| Phần 2 | `02_hair_bundles.html` | Bó (số sợi = bó × sợi trong), chỗ chạm cơ thể, điểm buộc, hình trụ tóc xoăn (√(chu vi² + chiều cao²))·tóc tết |
| Phần 3 | `03_hair_color.html` | Độ xám (0.299R + 0.587G + 0.114B), dải bóng ((ánh sáng + mắt) ÷ 2), tóc sáng, tỉ lệ bóng của tóc tối |
| Phần 4 | `04_hair_motion.html` | Gió (lực ∝ vận tốc gió²), đuổi chậm (khoảng cách ÷ tốc độ × 24 khung), tay và nước, cảm xúc phóng đại |
| Phần 5 | `05_ai_vfx.html` | Tám mảnh câu tóc, vẽ lại chỉ vùng tóc bị che, nhân gợi ý sợi × điền, số bó theo phong cách |
| Phần 6 | `06_failure_lab.html` | Thứ tự chẩn đoán + tám lỗi vẽ tóc + hiện tượng tên tóc làm đổi tuổi |
| Phần 7 | `practice/index.html` | Phòng thực hành: tiệm làm tóc·đường hầm gió·xưởng câu tóc·bàn chẩn đoán |

At the end of parts 1–6 there are **Try making it with prompts** and **prompt practice problems** (2 per part, with situation, step-by-step explanations, practice prompts, expected results, a checklist, and common mistakes). This page includes prompt (A) that generates the figure on this page, a comparison sentence (B) with the principle removed or altered, a result checklist, and a download of the reference images (`assets/refs/`).

All experiments run without external libraries, and the page is complete even without the image files.

## Hình
- All 37 images (8 cover + 21 body + 8 failure) were made with Genspark and reflected (2026-11-24). Request texts: `docs/image_requests/` (saved as `checklist.csv`).
- 11 comparison images (B results) are also reflected. Request texts: `docs/image_requests_make/`
- Expected-result images for the practice problems: 12 request texts in `docs/image_requests_ex/` (`python3 build/make_requests_ex.py`) — all 12 reflected. For 6 images that came out differently from intended, the first result was kept and a retry result was added (`docs/image_requests_ex_retry/`, 2nd attempt: `docs/image_requests_ex_retry2/`).
- When images arrive, place them as `assets/img/{name}.webp` and rerun `python3 build/build.py`; for the cover, also run `python3 build/make_og.py`.
- The cover is 16-bit RPG-style pixel art; the body is anime style (part 3 step 4 is black-and-white manga style, only part 5 step 4 is in my own style). The realistic style uses a fictional adult model cosplaying the character.

## Nguyên lý và nguồn
The principles in parts 1–4 refer to スタジオ・ハードデラックス, 『デジタルツールで描く！感情があふれ出るキャラの表情の描き方』(マイナビ, 2015), chapter 4 special feature 「髪の描き方」 pp.135–158. The formulas and technique sources (ITU-R BT.601, Marschner et al. 2003, Kajiya & Kay 1989, Jakobsen 2001, RePaint 2022, latent diffusion models 2022) are in the footer of each page.

## Build and checks
```
python3 build/build.py           # 페이지 + panels.js
python3 build/check_numbers.py   # 본문 숫자 검산
python3 build/make_og.py         # 공유 미리보기
python3 build/check_pages.py     # 390px·1280px 가로 넘침·콘솔 오류·깨진 실험 (로컬 서버 8765)
python3 build/check_missions.py  # 연습장 미션 판정 (로컬 서버 8765)
python3 build/check_banned.py     # 금지어 0건
python3 build/make_requests.py && python3 build/make_requests_make.py   # 그림 요청문
```
Writing policy: `docs/WRITING_POLICY.md` · Persona review: `docs/persona_review.md`

Text · Ahn Sangsun (Giám đốc điều hành M-Robo) · [Author profile](https://adminmrobo.github.io/who_am_i/who_am_i.html)
The character names, settings, and images may not be used without permission from the copyright holder, Ahn Sangsun.

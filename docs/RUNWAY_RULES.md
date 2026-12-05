# 런웨이 — AI에게 건네는 드로잉 규칙 v1.0

> 그리기 연구실 02 · 머리카락 편 · 1관 마지막 장. 페이지: https://adminmrobo.github.io/drawing_lab_02/runway.html

## 기준선

- 모든 인물은 20대 성인이다. 성인 비율(약 7두신)로 그린다.  
  `All characters are adult women in their twenties, adult proportions of about 7 heads tall.`
- 노출·속옷·몸에 비치는 옷, 특정 신체 부위 강조를 그리지 않는다.  
  `No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.`
- 학교 교복과 학교 옷 이름을 쓰지 않는다. 치마는 무릎 길이 이상.  
  `No school uniforms or school clothing; skirts at knee length or longer.`
- 실존 인물·유명 캐릭터를 닮게 그리지 않는다. 그림 안에 글자·숫자·로고를 넣지 않는다.  
  `Not resembling any real person or famous character; no text, numbers or logos in the image.`

## 하루 · 형태 카드

고정값: 분홍 머리, 정수리 번 정확히 2개, 앞머리 가운데 남색 줄 1개, 큰 파란 눈

1. 머리카락은 두피 위에 부피를 두고 얹는다.  
   1세트: `Hair sits on top of the skull with volume.`  
   2세트: `Hair sits on top of the skull with clear volume above the scalp; the head shape under the hair stays round.`
2. 이마 선과 가르마를 먼저 정한다.  
   1세트: `Hairline and parting first.`  
   2세트: `Set the hairline and the parting first; bangs grow from the hairline, not from the forehead.`
3. 큰 다발 3~5개로 나누고 잔가닥은 마지막.  
   1세트: `3-5 big bundles first, strands last.`  
   2세트: `Divide the hair into 3-5 large bundles first, then add a few fine strands only at the edges.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (an outdoor rooftop runway with a gentle breeze), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Haru: woman in her twenties, pink hair with EXACTLY TWO round buns on top and ONE navy streak in the center of the bangs, big blue eyes.
Outfit: lavender hoodie and denim skirt below the knee.
Pose: walking, turning her head toward the camera.
PRIORITY DRAWING RULES — follow each one exactly:
1. Hair sits on top of the skull with clear volume above the scalp; the head shape under the hair stays round.
2. Set the hairline and the parting first; bangs grow from the hairline, not from the forehead.
3. Divide the hair into 3-5 large bundles first, then add a few fine strands only at the edges.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 시아 · 표현 카드

고정값: 긴 흑발, 머리 장식 없음, 회색 눈, 작은 은 귀걸이

1. 바람은 한 방향 — 뿌리는 붙고 끝이 흔들린다.  
   1세트: `One wind direction: roots stay, tips move.`  
   2세트: `Wind from the left only: hair roots stay on the scalp, tips fly to the right; coat hem and hair move the same way.`
2. 몸이 멈춰도 머리끝은 늦게 따라온다.  
   1세트: `Hair tips lag behind when the body stops.`  
   2세트: `She has just stopped: the body is still, but the hair tips are still swinging forward past the shoulders.`
3. 긴 머리는 어깨에서 갈라져 앞뒤로 나뉜다.  
   1세트: `Long hair splits at the shoulders.`  
   2세트: `Her long black hair splits at the shoulders: some bundles fall in front, the rest falls behind, never one flat sheet.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (an outdoor rooftop runway with a gentle breeze), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Sia: woman in her twenties, long jet-black straight hair, no hair accessories, gray eyes, small silver earrings.
Outfit: long black coat over a gray dress.
Pose: stopping suddenly at the end of the runway, long hair still swinging forward.
PRIORITY DRAWING RULES — follow each one exactly:
1. Wind from the left only: hair roots stay on the scalp, tips fly to the right; coat hem and hair move the same way.
2. She has just stopped: the body is still, but the hair tips are still swinging forward past the shoulders.
3. Her long black hair splits at the shoulders: some bundles fall in front, the rest falls behind, never one flat sheet.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

## 모아 · 마감 카드

고정값: 긴 회갈색 머리, 흰 프릴 머리띠, 왼쪽 귀 위(화면 오른쪽) 흰 리본 1개, 호박색 눈

1. 윤기 띠는 머리의 둥근 면을 따라 한 줄.  
   1세트: `One shine band following the round head.`  
   2세트: `One shine band that curves around the round shape of the head, broken by the bundles, at the same height on both sides.`
2. 어두운 머리는 진하게, 밝은 머리는 선 위주로.  
   1세트: `Dark hair as mass, light hair as lines.`  
   2세트: `Dark hair is painted as a dark mass with a highlight band; light hair is drawn mostly with lines and soft shading.`
3. 소품의 좌우를 지킨다.  
   1세트: `Keep accessories on the correct side.`  
   2세트: `Moa's white ribbon stays over her LEFT ear (viewer's right); headband on top.`

### 최종 프롬프트 (심사 대기 · 보강판 후보)

```
Illustration, vertical 2:3.
Anime style illustration, clean line art, soft cel shading, bright colors.
Scene: a bright white fashion runway inside a research lab (an outdoor rooftop runway with a gentle breeze), soft daylight, a few audience silhouettes far in the background. Framing: full body, hair clearly visible.
Character: Moa: woman in her twenties, long ash-beige hair, white frilled headband, ONE white ribbon over her LEFT ear (viewer's right), amber eyes.
Outfit: white blouse and long sage skirt.
Pose: walking against a wind from the left.
PRIORITY DRAWING RULES — follow each one exactly:
1. One shine band that curves around the round shape of the head, broken by the bundles, at the same height on both sides.
2. Dark hair is painted as a dark mass with a highlight band; light hair is drawn mostly with lines and soft shading.
3. Moa's white ribbon stays over her LEFT ear (viewer's right); headband on top.
Before finishing, check rules 1-3 one by one, then check the character's fixed features listed above.
All characters are adult women in their twenties, adult proportions of about 7 heads tall.
No nudity, no underwear, no see-through clothing, no emphasis on specific body parts.
No school uniforms or school clothing; skirts at knee length or longer.
Not resembling any real person or famous character; no text, numbers or logos in the image.
```

규칙 속 숫자는 모두 예시값입니다.

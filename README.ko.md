<h1 align="center">Defrag</h1>

<p align="center">
  <a href="README.md">简体中文</a>
  &nbsp;·&nbsp;
  <a href="README.zh-Hant.md">繁體中文</a>
  &nbsp;·&nbsp;
  <a href="README.en.md">English</a>
  &nbsp;·&nbsp;
  <a href="README.ja.md">日本語</a>
  &nbsp;·&nbsp;
  <strong>한국어</strong>
</p>

<p align="center">
  <strong>매일 AI에게 질문하다 보면 문득 이런 생각이 들지 않나요? “AI는 나를 얼마나 잘 알까?”</strong>
</p>
<p align="center">
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/Agent%20Skills-SKILL.md-16796F" alt="Agent Skills · SKILL.md"></a>
  <a href="skills/defrag/SKILL.md"><img src="https://img.shields.io/badge/dynamic/regex?url=https%3A%2F%2Fraw.githubusercontent.com%2FStarryJia%2Fdefrag%2Fmain%2Fskills%2Fdefrag%2FSKILL.md&amp;search=%5E%5Cs%2Aversion%3A%5Cs%2A%5B%22%27%5D%3F%28%5B0-9%5D%5B0-9A-Za-z.%2B-%5D%2A%29&amp;flags=m&amp;replace=v%241&amp;label=%ED%98%84%EC%9E%AC%20%EB%B2%84%EC%A0%84&amp;color=16796F" alt="Defrag 현재 버전"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-16796F" alt="MIT 라이선스"></a>
</p>
<p align="center">
  <a href="#빠른-시작"><strong>빠른 시작</strong></a>
  &nbsp;·&nbsp;
  <a href="#수동-설치"><strong>수동 설치</strong></a>
  &nbsp;·&nbsp;
  <a href="#개인정보-보호와-접근-범위"><strong>개인정보 보호와 접근 범위</strong></a>
</p>

---

> **매번 비슷한 성격 검사 문항에 답하기 지치셨나요?**
> 평소에 하는 말과 관심사, 그때그때 느낀 감정과 내린 결정이 수십 개의 객관식 문항에 대한 답보다 당신이 어떤 사람인지 더 잘 보여 줄지도 모릅니다.

대규모 언어 모델은 당신이 고른 단어 하나하나에서 의미와 감정을 읽어 냅니다. 일상에서 무심코 쓴 글에도 습관과 무의식적인 생각, 익숙한 사고방식, 심지어 성격까지 묻어납니다.

**Defrag**를 써 보세요. 한마디만 건네면 대화 곳곳에 흩어진 단서를 모아 **질문하는 방식, 결정을 내리는 경향, 스스로 알아차리기 어려운 사고 패턴**을 짚어 줍니다. 미처 몰랐던 자신의 모습을 발견할 수도 있습니다.

### Defrag로 할 수 있는 일

Defrag는 인공지능(AI) 어시스턴트용 스킬입니다. 제삼자의 시선으로 대화와 글을 살펴보고, 왜 그런 선택을 했는지, 지금 겪는 어려움의 핵심이 무엇인지 이해하도록 돕습니다.

| 기능 | 설명 |
| --- | --- |
| **맹점 발견** | 스스로 생각하는 자신의 모습과 여러 상황에서 실제로 내린 결정을 비교합니다. 평소 눈치채지 못한 행동 습관과 그 습관으로 얻은 것, 치른 대가를 짚어 줍니다. |
| **정보의 편향 파악** | 정보의 출처를 거슬러 올라가 서로 일치하는 주장에 각각 독립적인 근거가 있는지 확인합니다. 판단을 바꿀 만한 사실이나 반례도 찾아냅니다. |
| **Spark · 영감** | 서로 무관해 보이는 경험에서 미처 알아채지 못한 연결점을 찾아 지금의 고민을 다른 각도에서 바라볼 수 있도록 돕습니다. 더 이야기하고 싶다면 그 발견을 바탕으로 자신에게 맞는 방향을 함께 찾아봅니다. |
| **성격 유형 추정** | 마이어스·브릭스 성격 유형 지표(MBTI)에 관해 직접 물어보면, 판단할 자료가 충분할 때 가장 가능성이 높은 유형과 그 근거를 알려 줍니다. |
| **맞춤형 프로필 이미지 제작** | 유형을 추정한 뒤 [나만의 프로필 이미지](skills/defrag/references/icon.md)를 만들지 물어봅니다. 유형을 직접 지정해도 됩니다. 동의하면 어시스턴트가 [16Personalities 공식 사이트](https://www.16personalities.com/ko/성격-유형)의 해당 캐릭터를 참고해 당신의 경험을 그림에 담습니다. 원본 이미지를 따로 준비할 필요는 없습니다. |

> [!NOTE]
> **기본 분석 범위**
> Defrag는 명시적으로 허용한 경우에만 이 기기에서 AI 어시스턴트와 나눈 대화를 찾아 분석합니다. 소셜 미디어의 비공개 메시지를 **임의로 가져오지 않습니다**.
>
> 더 다양한 관점에서 분석을 받고 싶다면 개인정보를 지운 대화 기록이나 개인 메모 등을 직접 공유할 수 있습니다.

---

## 빠른 시작

평소 사용하는 어시스턴트에게 아래 메시지를 보내세요. 어시스턴트가 Defrag를 설치한 다음, 허용한 범위 안에서 이 기기에 있는 다른 어시스턴트와의 대화를 찾습니다.

```text
Defrag(https://github.com/StarryJia/defrag)를 설치해 줘.
먼저 이 컴퓨터에 어떤 AI 어시스턴트가 설치돼 있는지 알려 줘.
내가 목록을 보고 고를 때까지 기다렸다가, 선택한 어시스턴트와 나눈 대화만 살펴봐 줘.
네 눈에 내가 어떤 사람으로 보이는지 말해 줘. 특히 너는 진작 알아챘는데 나만 아직 모르는 점이 궁금해.
```

설치에 실패하면 [Defrag 기본 지침](skills/defrag/SKILL.md)의 내용을 대화창에 붙여 넣으세요.

> **설치를 담당하는 어시스턴트에게**
>
> 기본 지침에 따라 `skills/defrag/` 디렉터리 전체를 설치하세요. 사용자가 설치만 요청한 경우에는 설치 후 작업을 마치세요. 분석도 요청했다면 같은 대화에서 이어 가세요. 읽기 전용 환경이라면 허용된 자료를 이번 대화에서만 일시적으로 사용한다고 알려 주세요.

---

## 수동 설치

Codex를 사용한다면 Node.js에 포함된 `npx`로 [skills 설치 도구](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)를 실행하세요.

```sh
npx skills add StarryJia/defrag --skill defrag -a codex -g -y
```

| 상황 | 방법 |
| --- | --- |
| **다른 어시스턴트** | [지원 목록](https://github.com/vercel-labs/skills/blob/main/docs/agents.md)에서 해당 어시스턴트의 식별자를 찾아 명령어의 `codex`를 바꾸세요. TRAE 중국 본토 버전은 `trae-cn`, ZCode는 `zcode`를 사용합니다. |
| **WorkBuddy** | [스킬 패널](https://www.workbuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)에서 ‘스킬 추가 → 스킬 업로드’(중국어 화면에서는 ‘添加技能 → 上传技能’)를 선택하세요. |
| **이전 버전에서 업그레이드** | 새 버전이 정상적으로 작동하는지 확인한 후 `defrag-import`, `defrag-soul`, `defrag-mbti`를 비활성화할 수 있습니다. 기존 프로필은 옮길 필요가 없습니다. |
| **로컬 설치** | `skills/defrag/` 디렉터리 전체를 어시스턴트의 스킬 디렉터리에 복사하거나 저장소 최상위 디렉터리에서 아래 명령어를 실행하세요. |

```sh
npx skills add ./skills/defrag -a codex -g -y
```

---

## 개인정보 보호와 접근 범위

| 항목 | 설명 |
| --- | --- |
| **읽기 범위** | 사용자가 대화 기록 검토를 명시적으로 요청한 경우에만 어시스턴트가 허용된 범위에서 [기기 내 대화를 찾습니다](skills/defrag/references/discovery.md). 읽을 수 있는 내용은 기기, 버전, 권한에 따라 다릅니다. Defrag는 어시스턴트의 장기 기억에 접근하지 않습니다. |
| **자료 공유** | 개인정보를 지운 [대화 화면 캡처, 내보낸 파일, 개인 메모, 일기](skills/defrag/references/import.md)를 제공하거나 개인 블로그 링크를 공유할 수 있습니다. 업로드한 내용은 사용 중인 언어 모델이 처리합니다. 공유할 권한이 있는 자료만 제공하세요. |
| **프로필 저장** | 사용자가 명시적으로 저장을 요청할 때만 [프로필](skills/defrag/references/profile.md)을 만듭니다. 기본 저장 위치는 `~/.defrag/`입니다. 다른 위치에 저장하려면 환경 변수 `DEFRAG_HOME`에 절대 경로를 지정하세요. |

---

## 라이선스

Defrag는 [MIT 라이선스](LICENSE)로 공개됩니다.

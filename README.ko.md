# Design UI UX — AI Agent Skill for HTML + Tailwind Prototypes

[English](README.en.md) | [简体中文](README.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | 한국어 | [Español](README.es.md) | [Français](README.fr.md) | [Deutsch](README.de.md)

코딩 도우미에서 쓰는 UI/UX 디자인 스킬입니다. 참고할 디자인과 스타일을 고르면 요구사항에 맞춰 HTML + Tailwind 프로토타입을 만듭니다. 완성된 파일은 브라우저에서 열어 볼 수 있습니다.

[Cat의 Flutter 동영상 강좌](https://ducafecat.com/)

[Flutter 패키지](https://flutter.ducafecat.com/)

## Skills

| 스킬 | 용도 |
| --- | --- |
| design-ui-ux | UI 프로토타입 제작 |
| design-styles | 디자인 주석과 스타일·컴포넌트 문서 작성 |

## 설치

프로젝트 폴더에서 실행하세요.

```bash
npx skills add ducafecat/design-ui-ux
```

## 사용 방법

### 1. 디자인 참고 자료 찾기

무엇을 만들지, 누가 사용할지, 어떤 화면이 필요한지 설명합니다. 제품 요구사항 문서(PRD)가 있다면 경로를 함께 적습니다.

```text
$design-ui-ux 샤오홍슈(Xiaohongshu) 앱의 모바일 UI를 디자인해 줘

참고 자료
docs/prd.md
```

![디자인 참고 자료 검색 결과](images/1795618228981.png)

![참고 자료 선택 미리보기](images/1796079323447.png)

### 2. 디자인 방향 선택하기

`design/preview.html`을 엽니다.

![디자인 방향 선택](images/1796079456735.png)

마음에 드는 참고 자료를 고릅니다. 적당한 것이 없다면 다른 후보를 보여 달라고 요청합니다.

프롬프트

```text
1
```

### 3. 시각 스타일 선택하기

![시각 스타일](images/1796079615482.png)

이 예시에서는 모든 스타일로 홈 화면을 하나씩 만들어 나란히 비교했습니다.

프롬프트

```text
1번부터 15번까지 각각 홈 화면을 만들어 나란히 비교할 수 있게 보여 줘
```

![홈 화면 나란히 비교](images/1796079669170.png)

`design/homepage-comparison.html`을 엽니다.

![탐색 홈 화면 스타일 비교](images/1796079761356.png)

원하는 스타일을 선택합니다.

프롬프트

```text
2
```

![색상 팔레트 선택](images/1796080505795.png)

프롬프트

```text
5
```

### 4. 프로토타입 만들기

상호작용 애니메이션을 선택합니다.

![상호작용 애니메이션 선택](images/1796080629993.png)

프롬프트

```text
추천 설정으로 바로 만들어 줘
```

![프로토타입 제작](images/1796080673142.png)

`design/index.html`을 엽니다.

![프로토타입](images/1796080739909.png)

### 5. 디자인 문서 내보내기

프롬프트

```text
$design-styles
```

출력 파일

| 파일 | 설명 |
| --- | --- |
| `design/screen.html` | 화면을 나란히 배치한 주석 포함 디자인 |
| `design-styles/annotation-notes.md` | 디자인 주석을 정리한 문서 |
| `design-styles/style-spec.html` | 색상, 글꼴, 모서리 반경, 여백, 테두리 등 |
| `design-styles/component-spec.html` | 버튼, 텍스트, 입력 필드, 양식, 카드 등 |

화면 모아 보기

`design/screen.html`을 엽니다.

![화면 모아 보기](images/1796081243506.png)

스타일 가이드

`design-styles/style-spec.html`을 엽니다.

![스타일 가이드](images/1796081277034.png)

컴포넌트 문서

`design-styles/component-spec.html`을 엽니다.

![컴포넌트 문서](images/1796081299324.png)

## 환경 요구사항

- 설치에는 Node.js 22.20 이상과 npm / npx가 필요합니다. 생성된 HTML 페이지를 여는 데는 Node.js가 필요하지 않습니다.
- 로컬 데이터 검색에는 Python 3가 필요하며 외부 패키지는 필요하지 않습니다. Python 없이도 디자인 지침에 따라 페이지를 만들 수 있지만 로컬 검색은 사용할 수 없습니다.
- 참고 자료 검색과 화면 확인에는 스크린샷 및 로컬 HTML 미리 보기를 지원하는 브라우저가 필요합니다. 기본은 Ego Lite이며 `ego-browser` 스킬을 별도로 설정해야 합니다. 스킬 설명에 따라 다른 브라우저도 사용할 수 있습니다.
- 제작 중 Tailwind를 컴파일해야 합니다. 최종 HTML을 Node.js, CDN 또는 실행 시 빌드 없이 열 수 있도록 전달 전에 컴파일합니다.

## 피드백과 라이선스

개선 사항을 제출하기 전에 [CONTRIBUTING.md](CONTRIBUTING.md)를 읽어 주세요. 변경 이력은 [CHANGELOG.md](CHANGELOG.md), 민감한 문제는 [SECURITY.md](SECURITY.md)를 참고하세요. 재현 가능한 문제는 [GitHub Issues](https://github.com/ducafecat/design-ui-ux/issues)에 보고합니다.

이 프로젝트는 [MIT 라이선스](LICENSE)로 제공됩니다. 타사 코드, 데이터, 글꼴, 이미지 및 기타 자료에는 각 자료의 라이선스가 적용됩니다. 상위 프로젝트 표기와 출처 기록은 [NOTICE.md](NOTICE.md)를 참고하세요.

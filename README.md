# VoicePilot

VoicePilot은 한국어 음성 명령으로 Windows PC를 제어하는 음성 비서 프로젝트입니다. faster-whisper와 규칙 기반 명령어 분석기를 활용하여 프로그램 실행, 웹 검색, 파일 열기 기능을 제공하며, 데스크톱 캐릭터 '피코'를 통해 사용자의 입력 및 처리 상태를 표시합니다.

## 1. 주요 기능

- **음성 인식:** 호출어 감지 및 한국어 음성 명령의 텍스트 변환
- **프로그램 실행:** 메모장, 계산기, Google Chrome 실행
- **웹 검색:** 검색어를 Google 검색 URL로 변환하여 기본 브라우저에서 열기
- **파일 열기:** 바탕화면, 문서, 다운로드 폴더와 하위 폴더에서 파일 검색 및 열기
- **GUI:** 대기, 녹음, 처리, 성공 상태 표시와 캐릭터 이동 및 크기 변경
- **예외 처리:** 알 수 없는 명령, 부정 명령, 빈 검색어, 지원하지 않는 폴더, 파일 검색 실패 및 중복 검색 결과 처리

## 2. 개발 환경 및 사용 라이브러리

- OS: Windows 11
- Python: 3.12
- 현재 GUI 음성 인식 모델: faster-whisper base (CPU, int8)

| 라이브러리 | 역할 |
| --- | --- |
| faster-whisper | 한국어 음성 인식 |
| sounddevice | 마이크 음성 녹음 |
| numpy | 음성 데이터 처리 및 실험 분석 |
| PyAutoGUI | Windows 실행 창 및 키보드 자동화 |
| Pyperclip | 한글 파일 경로 등 클립보드 전달 |
| PySide6 | 데스크톱 캐릭터 GUI 및 음성 처리 스레드 |

PC 제어에는 Python 표준 라이브러리 `os`, `winreg`, `pathlib`, `shutil`, `urllib.parse`, `time`도 사용합니다.

## 3. 시스템 구조

```mermaid
flowchart TD
    A[호출어 녹음 및 인식] --> B{호출어 일치?}
    B -->|아니오| A
    B -->|예| C[5초 명령어 녹음]
    C --> D[faster-whisper 음성 인식]
    D --> E{종료 명령?}
    E -->|예| F[프로그램 종료]
    E -->|아니오| G[규칙 기반 명령어 분석]
    G -->|unknown| H[재입력 또는 호출어 대기]
    H -->|재입력| C
    H -->|최대 시도 도달| A
    G -->|지원 명령| I[PC 제어 모듈]
    I --> J[실행 결과 및 처리 시간 출력]
    J --> A
```

호출어는 2초 단위로 녹음하며, 명령어는 5초 단위로 녹음합니다. 명령어가 인식되지 않거나 `unknown`으로 분류되면 최대 3회까지 녹음합니다. GUI는 QThread를 이용해 음성 처리와 화면 표시를 분리합니다.

## 4. 설치 및 실행 방법

Windows에서 Python 3.12 및 사용 가능한 마이크가 필요합니다. 프로젝트 폴더를 열고 PowerShell에서 다음 명령어를 실행합니다.

### 가상환경 생성 및 활성화

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

PowerShell 실행 정책 때문에 활성화가 차단되는 경우에만 현재 터미널 세션의 정책을 변경한 뒤 다시 활성화합니다.

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\.venv\Scripts\Activate.ps1
```

### 라이브러리 설치

```powershell
python -m pip install -r requirements.txt
```

### GUI 실행

```powershell
python -m gui.desktop_pet
```

최초 실행 시 모델이 로컬에 없으면 다운로드가 필요하므로 인터넷 연결이 필요할 수 있습니다. 모델 준비가 끝날 때까지 기다려 주세요. Chrome 실행 기능은 Chrome이 설치되어 있어야 하며, 웹 검색에는 인터넷 연결이 필요합니다.

## 5. 사용 방법

1. 피코 캐릭터가 나타나고 호출어 대기 상태가 될 때까지 기다립니다.
2. '피코야'라고 말합니다. (피꼬야, 삐코야도 호출어로 허용됩니다.)
3. '말씀하세요!'가 표시되면 5초 녹음 구간 안에 명령어를 말합니다.
4. GUI 말풍선 및 터미널에서 처리 결과를 확인합니다.

| 기능 | 음성 명령 예시 |
| --- | --- |
| 프로그램 실행 | 메모장 실행해줘 |
| 프로그램 실행 | 계산기 열어줘 |
| 프로그램 실행 | 크롬 실행해줘 |
| 웹 검색 | 인공지능 검색해줘 |
| 파일 열기 | 바탕화면에 있는 사과 파일 열어줘 |
| 파일 열기 | 문서에 있는 보고서 파일 열어줘 |
| 프로그램 종료 | 종료해줘 |

파일 열기는 지정 폴더 및 하위 폴더에서 파일명 일부를 검색합니다. 일치하는 파일이 없거나 여러 개이면 오류 메시지를 반환합니다.

캐릭터를 마우스로 드래그하여 이동할 수 있으며, 우클릭 메뉴에서 크기 변경 또는 **피코 종료**를 선택할 수 있습니다. 음성으로 종료하려면 호출어 인식 후 '종료해줘'라고 말합니다.

## 6. 프로젝트 구조

```text
voicePilot/
├── speech/              # 음성 인식, 호출어 감지, 명령어 분석, 오류 보정 연구
├── control/             # 프로그램 실행, 웹 검색, 파일 열기, 실행 결과 반환
├── gui/                 # 데스크톱 캐릭터 및 음성 처리 스레드
│   ├── assets/          # 캐릭터 상태별 이미지
│   ├── desktop_pet.py   # GUI 진입점
│   └── voice_worker.py  # 음성 처리 및 실험 측정 로그
├── dataset/             # 실험용 명령어 및 정답 데이터
├── experiments/         # 모델, 파서, 보정, RMS 등 비교 실험 코드
├── docs/                # 실험 보고서 01~09
├── results/             # 실험 결과 CSV 및 분석 자료
├── main.py              # CLI 진입점
├── requirements.txt    # 필요 라이브러리
├── README.md
└── LICENSE
```

### 주요 모듈

| 파일 | 역할 |
| --- | --- |
| `speech/recognition.py` | 모델 로딩, 음성 녹음 및 텍스트 변환 |
| `speech/wake_word.py` | 호출어 정규화 및 일치 검사 |
| `speech/command_parser.py` | 규칙 기반 명령 유형 및 실행 대상 추출 |
| `speech/error_correction.py` | 한글 자모 기반 오류 보정 연구 |
| `control/gui_utils.py` | Windows 실행 창(Win + R) 조작 |
| `control/app_launcher.py` | 프로그램 실행 |
| `control/web_search.py` | 검색 URL 생성 및 브라우저 열기 |
| `control/file_opener.py` | 사용자 폴더 탐색 및 파일 열기 |
| `control/executor.py` | 명령별 기능 호출, 예외 처리 및 처리 시간 반환 |

### 명령 인터페이스 (음성 분석 → PC 제어)

```python
{"type": "open_app", "target": "chrome"}
{"type": "web_search", "query": "오늘 날씨"}
{"type": "open_file", "name": "보고서", "folder": "documents"}
{"type": "unknown", "raw_text": "인식된 원문"}
```

### 결과 인터페이스 (PC 제어 → GUI)

```python
{
    "success": True,
    "message": "chrome 실행 요청 완료",
    "elapsed": 1.523
}
```

위 값은 인터페이스 예시입니다. `elapsed`는 PC 제어 요청 처리 시간(초)이며 음성 인식 및 명령어 분석 시간은 포함하지 않습니다. `success=True`는 실행 요청 과정에서 예외가 발생하지 않았음을 뜻하며, 실제 화면에서 프로그램이나 파일이 완전히 열렸는지는 자동 검증하지 않습니다.

## 7. 실험 및 성능 평가

음성 인식 모델, 명령어 분석 방식, 오류 보정 및 실제 통합 시스템의 성능을 평가하였습니다. 상세 실험 방법과 결과는 다음 문서를 참고할 수 있습니다.

| 실험 | 내용 |
| --- | --- |
| [Experiment 01](docs/experiment_01.md) | Whisper 모델 크기에 따른 한국어 음성 인식 성능 비교 |
| [Experiment 02](docs/experiment_02.md) | 문맥 프롬프트를 활용한 한국어 음성 인식 성능 개선 |
| [Experiment 03](docs/experiment_03.md) | 한글 자모 기반 음성 인식 오류 보정 |
| [Experiment 04](docs/experiment_04.md) | 규칙 기반 명령어 분석기 개선 및 성능 평가 |
| [Experiment 05](docs/experiment_05.md) | 음성 활동 감지(VAD) 기초 연구 |
| [Experiment 06](docs/experiment_06.md) | 전체 기능 통합 성능 평가 |
| [Experiment 07](docs/experiment_07.md) | 무음 및 주변 소음 환경 안정성 평가 |
| [Experiment 08](docs/experiment_08.md) | 잘못된 명령 입력에 대한 실행 방지 평가 |
| [Experiment 09](docs/experiment_09.md) | 고정 녹음 및 연속 명령 입력 평가 |

### 통합 시스템 주요 결과

| 평가 항목 | 결과 |
| --- | --- |
| 명령 유형 분류 정확도 | 100% (10/10) |
| 의도 일치 실행 요청 성공률 | 70% (7/10) |
| 실행 요청 성공률 | 90% (9/10) |
| 평균 전체 처리 시간 | 8.275초 |
| 무음·소음 실험 중 관측된 비정상 명령 입력 차단 | 4/4건 |
| 잘못된 명령 입력의 오실행 방지 | 로그 기준 8/8건 |
| 발화 중 2초 정지 | 2/2회 의도 일치 요청 성공 |
| 발화 중 5초 정지 | 0/2회 성공 |
| 연속 명령 입력 | 0/2회 성공 |

통합 평가(실험 06~09)는 base 모델 및 현재 규칙 기반 파서를 사용한 GUI를 대상으로 수행했습니다. 자모 보정 및 VAD 동적 녹음은 별도 연구 단계이며 현재 GUI에는 연결되어 있지 않습니다.

전체 처리 시간은 명령어 녹음 시작부터 실행 함수 반환까지로, 호출어 대기 및 실제 화면 표시 완료 시간은 제외합니다. 실험 횟수가 적으며 일부 무음·소음 조건과 발화 간격은 별도로 계측되지 않았으므로 결과의 일반화에는 한계가 있습니다. 마지막 실험은 재실험 결과를 본 분석에 사용했습니다.

원본 결과 데이터: [통합 실험](results/integration_test.csv) · [무음 및 소음](results/noise_test.csv) · [오실행 방지](results/safety_test.csv) · [고정 녹음](results/recording_test.csv)

## 8. 테스트

프로젝트 루트에서 다음 명령어로 개별 모듈을 테스트할 수 있습니다.

```powershell
python test_parser.py
python test_pipeline.py
python mic_test.py
```

`test_pipeline.py`는 실제 마이크 녹음이 아닌 테스트 문장을 사용합니다. 실제 통합 동작은 GUI를 실행하여 확인합니다.

## 9. 팀 역할

| 구분 | 주요 담당 |
| --- | --- |
| A파트 | 음성 인식 및 명령어 분석 구현, 모델·프롬프트·자모 보정·파서 성능 비교, VAD 기초 연구 |
| B파트 | PC 제어 및 예외 처리 구현, 통합 시스템 측정 코드 추가, 실험 06~09 수행 및 결과 정리 |

## 10. 한계점 및 향후 개선 방향

- 호출어 오인식 및 반복 호출 문제 개선
- 검색어와 파일명의 음성 인식 오류 보정 및 실행 대상 재확인
- VAD와 발화 종료 감지를 활용한 동적 녹음 방식 적용 검토
- 복합 명령어 분리 및 순차 실행 지원
- PC 제어 처리 시간 단축 및 실제 실행 완료 여부 검증
- 다양한 사용자와 소음 환경에서 추가 성능 평가

## 11. 라이선스

본 프로젝트는 [MIT License](LICENSE)를 따릅니다. 사용한 외부 라이브러리는 각각의 라이선스를 따릅니다.

사용한 외부 오픈소스의 버전, 출처 및 라이선스는
[외부 오픈소스 및 라이선스](docs/third_party_licenses.md)를 참고하십시오.

## 12. 개발 및 협업 기록

- [팀원별 역할 및 GitHub 협업 기록](docs/collaboration.md)
- [개발 일정 및 문제 해결 과정](docs/development_log.md)
- [작성자별 커밋 기록](docs/git_contributors.txt)
- [브랜치 및 병합 기록](docs/git_graph.txt)
- [전체 개발 이력](docs/git_history.txt)

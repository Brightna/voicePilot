# 외부 오픈소스 및 라이선스

VoicePilot은 다음 오픈소스 라이브러리를 활용하여 개발되었습니다.

## 1. 프로젝트 자체 라이선스

VoicePilot은 MIT License를 따릅니다.
자세한 내용은 저장소 루트의 LICENSE 파일을 참고하십시오.

## 2. 사용한 외부 오픈소스

| 라이브러리 | 개발 환경 버전 | 사용 목적 | 라이선스 | 출처 |
|---|---|---|---|---|
| NumPy | 2.5.5 | 음성 데이터 처리 | BSD-3-Clause 및 포함 구성요소별 라이선스 | https://github.com/numpy/numpy |
| SoundDevice | 0.5.6 | 마이크 음성 입력 | MIT | https://github.com/spatialaudio/python-sounddevice |
| Faster-Whisper | 1.2.1 | 음성 인식 | MIT | https://github.com/SYSTRAN/faster-whisper |
| PyAutoGUI | 0.9.54 | PC 자동 제어 | BSD-3-Clause | https://github.com/asweigart/pyautogui |
| Pyperclip | 1.11.0 | 클립보드 텍스트 처리 | BSD-3-Clause | https://github.com/asweigart/pyperclip |
| PySide6 | 6.12.0 | 데스크톱 GUI 구현 | LGPL-3.0-only OR GPL-2.0-only OR GPL-3.0-only | https://github.com/pyside/pyside-setup |

## 3. 세부 라이선스 사항

NumPy의 설치 패키지에는 다음 라이선스가 명시되어 있습니다.

BSD-3-Clause AND 0BSD AND MIT AND Zlib AND CC0-1.0

PySide6의 사용 및 재배포 시에는 적용되는 Qt 라이선스의
조건을 준수해야 합니다.

## 4. 라이선스 확인 방법

- Faster-Whisper 및 PyAutoGUI 원본 저장소의 LICENSE 확인
- Python pip show 명령어를 통한 설치 버전 확인
- importlib.metadata를 통한 패키지 라이선스 확인

위 목록은 requirements.txt에 명시된 직접 의존성을 기준으로
작성되었습니다. 간접 의존성 및 모델 가중치에는 별도의
라이선스가 적용될 수 있습니다.

각 외부 오픈소스의 저작권은 해당 개발자 및 기여자에게 있으며,
VoicePilot 자체 MIT 라이선스가 외부 구성요소의 라이선스를
대체하지 않습니다. 외부 구성요소를 재배포하는 경우 해당
라이선스의 고지 및 배포 조건을 준수해야 합니다.

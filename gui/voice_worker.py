
import time

from PySide6.QtCore import QThread, Signal

from speech.recognition import (
    load_model,
    record_audio,
    transcribe_audio
)
from speech.wake_word import detect_wake_word
from speech.command_parser import parse_command
from control import execute


class VoiceWorker(QThread):
    state_changed = Signal(str)
    message_changed = Signal(str)
    exit_requested = Signal()

    def run(self):
        try:
            self.message_changed.emit("준비 중...")
            load_model("base")

            while not self.isInterruptionRequested():

                # 1. 호출어 대기
                self.state_changed.emit("idle")
                self.message_changed.emit("피코야! 라고 불러 줘.")

                audio = record_audio(2)
                text = transcribe_audio(audio, "base")
                print("호출어 인식 결과:", repr(text))

                if self.isInterruptionRequested():
                    break

                if not detect_wake_word(text):
                    continue

                # 2. 명령어 듣기 준비
                self.state_changed.emit("listening")
                self.message_changed.emit("잠시만요!")
                time.sleep(1)

                # 3. 명령어 녹음 및 재시도
                for attempt in range(3):

                    if self.isInterruptionRequested():
                        return

                    self.state_changed.emit("listening")
                    self.message_changed.emit("말씀하세요!")

                    record_start = time.perf_counter()
                    audio = record_audio(5)
                    record_end = time.perf_counter()

                    if self.isInterruptionRequested():
                        return

                    self.state_changed.emit("thinking")
                    self.message_changed.emit("생각 중...")

                    text = transcribe_audio(audio, "base")
                    asr_end = time.perf_counter()

                    print("명령어 인식 결과:", repr(text))
                    print(f"[실험] 음성 인식 시간: {asr_end - record_end:.3f}초")

                    if self.isInterruptionRequested():
                        return

                    # 음성 종료 명령
                    if "종료" in text:
                        self.message_changed.emit("다음에 또 만나요!")
                        time.sleep(1)
                        self.exit_requested.emit()
                        return

                    command = parse_command(text)
                    print("[실험] 명령어 분석 결과:", command)
                    print("[실험] 실행 차단 여부:", command["type"] == "unknown")

                    # 인식 실패 시 재녹음
                    if not text.strip() or command["type"] == "unknown":

                        if attempt < 2:
                            self.state_changed.emit("listening")
                            self.message_changed.emit(
                                "다시 말씀해 주세요!"
                            )
                            time.sleep(1.5)
                            continue

                        self.message_changed.emit(
                            "피코를 다시 불러 주세요!"
                        )
                        break

                    # 4. 명령 실행
                    result = execute(command)
                    end_time = time.perf_counter()

                    print("[실험] 실행 성공 여부:", result["success"])
                    print("[실험] 실행 메시지:", result["message"])
                    print(f"[실험] PC 제어 시간: {result['elapsed']:.3f}초")
                    print(f"[실험] 녹음 이후 처리 시간: {end_time - record_end:.3f}초")
                    print(f"[실험] 전체 처리 시간: {end_time - record_start:.3f}초")
                    print("=" * 50)

                    if result["success"]:
                        self.state_changed.emit("success")

                    self.message_changed.emit(result["message"])
                    break

                # 5. 결과 표시 후 대기
                for _ in range(20):
                    if self.isInterruptionRequested():
                        break

                    time.sleep(0.1)

        except Exception as e:
            self.message_changed.emit(f"오류: {e}")
            print("음성 처리 오류:", e)

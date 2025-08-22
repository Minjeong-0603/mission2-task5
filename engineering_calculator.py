# engineering_calculator.py
# Python 3.x / PyQt5
# 계산 기능 없음: 버튼 입력 → 표시창에 그대로 누적
# PEP 8 스타일 준수, 표준 라이브러리 및 PyQt5만 사용

import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QGridLayout, QVBoxLayout,
    QLineEdit, QPushButton, QSizePolicy
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont


class EngineeringCalculator(QWidget):
    """
    아이폰 가로 과학용 계산기와 유사한 버튼 배치의 UI.
    - 계산 로직 없이 입력만 누적.
    - 숫자/기호/함수 키 모두 입력창에 그대로 추가.
    """

    def __init__(self):
        super().__init__()
        self._init_ui()

    def _init_ui(self) -> None:
        self.setWindowTitle('Engineering Calculator')
        # 가로 레이아웃에 맞춰 넉넉한 크기. 필요하면 창 크기만 조정하세요.
        self.setMinimumSize(900, 360)

        main = QVBoxLayout(self)
        main.setContentsMargins(12, 12, 12, 12)
        main.setSpacing(10)

        # 표시창 (아이폰처럼 오른쪽 정렬, 큰 글꼴)
        self.display = QLineEdit('0', self)
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignRight)
        self.display.setFont(QFont('Arial', 26))
        # 한 줄만 보이도록 고정 높이
        self.display.setFixedHeight(56)
        main.addWidget(self.display)

        # 버튼 배치 (아이폰 과학용 계산기와 유사한 순서/그룹)
        # 참고: 실제 iOS는 '2nd' 토글에 따라 키가 바뀌지만, 본 과제에서는 고정 표기.
        # 색상/모양 동일 요구는 아니므로 기본 버튼 스타일 사용.
        rows = [
            # 메모리/괄호/랜덤
            ['(', ')', 'mc', 'm+', 'm-', 'mr', 'Rand', 'π', 'e', 'AC'],
            # 삼각/초월함수(일부)
            ['sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh', 'ln', 'log₁₀', 'x!', '+/−'],
            # 거듭제곱/루트/역수
            ['x²', 'x³', 'xʸ', '√', '³√', 'ʸ√x', '1/x', 'eˣ', '10ˣ', '%'],
            # 일반 연산(나눗셈까지)
            ['7', '8', '9', '÷', '4', '5', '6', '×', '1', '2'],
            # 일반 연산(이하 +, -, = 포함)
            ['3', '0', '.', '=', '+', '−']
        ]

        grid = QGridLayout()
        grid.setSpacing(6)

        # 버튼 크기 정책(가로로 넓게 늘어나도록)
        size_policy = QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

        # 아이폰은 키 크기가 서로 다르지만, 여기서는 일괄적인 Grid로 구현
        # 가독성을 위해 열 수를 고정하지 않고 행마다 이어붙입니다.
        row_index = 0
        for row in rows:
            col_index = 0
            for label in row:
                btn = QPushButton(label, self)
                btn.setSizePolicy(size_policy)
                btn.setFont(QFont('Arial', 16))
                btn.clicked.connect(lambda _, t=label: self.on_button(t))
                grid.addWidget(btn, row_index, col_index)
                col_index += 1
            row_index += 1

        main.addLayout(grid)

    # ===== 입력 처리 =====
    def on_button(self, text: str) -> None:
        """
        모든 버튼은 입력창에 그대로 누적.
        - 숫자/소수점: 일반적으로 누적
        - AC: 초기화
        - +/−: 간단 토글(문자열 레벨)
        - 그 외: 표기 그대로 누적(계산 기능 없음)
        """
        if text == 'AC':
            self.display.setText('0')
            return

        if text == '+/−':
            s = self.display.text()
            if s == '0' or s == '':
                self.display.setText('−0')
            else:
                # 유니코드 '−'(U+2212)와 일반 '-' 모두 토글
                if s.startswith('−'):
                    self.display.setText(s[1:])
                elif s.startswith('-'):
                    self.display.setText(s[1:])
                else:
                    self.display.setText('−' + s)
            return

        current = self.display.text()

        # 처음이 '0'일 때 숫자/소수점/괄호/함수의 자연스러운 시작 처리
        if current == '0':
            if text in ['.', ')', 'mc', 'm+', 'm-', 'mr', 'Rand', 'π', 'e',
                        'sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh',
                        'ln', 'log₁₀', 'x!', 'x²', 'x³', 'xʸ',
                        '√', '³√', 'ʸ√x', '1/x', 'eˣ', '10ˣ',
                        '÷', '×', '−', '+', '%', '=']:
                # 0 다음에 바로 이런 기호를 누르면 '0'을 유지한 채 기호를 붙임
                new_text = current + ' ' + text + ' '
            elif text == '(':
                new_text = text
            else:
                # 숫자나 π, e 등 값으로 시작하면 0을 대체
                new_text = text
            self.display.setText(new_text)
            return

        # 일반적인 누적 규칙(간단한 공백 가독성 부여)
        if text in ['÷', '×', '−', '+', '%', '=', ')']:  # 닫는 괄호/연산자 앞뒤로 공백
            new_text = current.rstrip() + ' ' + text + ' '
        elif text in ['(', 'sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh',
                      'ln', 'log₁₀', 'x!', 'x²', 'x³', 'xʸ',
                      '√', '³√', 'ʸ√x', '1/x', 'eˣ', '10ˣ',
                      'mc', 'm+', 'm-', 'mr', 'Rand']:
            new_text = current.rstrip() + ' ' + text
            # 함수형은 괄호 열어주는 UI 짧은 도움(필수 아님)
            if text in ['sin', 'cos', 'tan', 'sinh', 'cosh', 'tanh', 'ln', 'log₁₀']:
                new_text += '('
        else:
            # 숫자, '.', 'π', 'e' 등은 공백 없이 붙임
            new_text = current + text

        self.display.setText(new_text)


def main() -> None:
    app = QApplication(sys.argv)
    w = EngineeringCalculator()
    w.show()
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()

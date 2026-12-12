# My Portfolio

## 1. About Me

안녕하세요. 한국외국어대학교 수학과에 재학 중인 학생입니다.

수학과 프로그래밍에 관심이 있으며, 현재 객체지향 프로그래밍을 공부하고 있습니다.

## 2. Interests

- Mathematics
- Python
- Artificial Intelligence
- Object-Oriented Programming

---

## 3. OOP Study

기존에는 객체지향 프로그래밍 학습 내용을 직접 작성하였으나,
Python의 클래스와 객체를 활용하여 학습 내용을 관리하고
자동으로 페이지를 생성하도록 개선하였다.

[객체지향 프로그래밍 학습 내용 보기](study.html)

---

## 4. Python Practice

객체지향 프로그래밍을 활용하여 학습 내용을 관리하는 간단한 코드를 작성하였다.

### 기존 실습 코드

```python
class StudyNote:
    def __init__(self, title, content):
        self.title = title
        self.content = content

    def show(self):
        print(self.title)
        print(self.content)


notes = [
    StudyNote("클래스", "객체를 만들기 위한 설계도"),
    StudyNote("캡슐화", "객체의 내부 정보 관리"),
    StudyNote("객체의 협력", "객체 간 역할 분담"),
    StudyNote("상속", "기존 클래스의 기능 재사용")
]

for note in notes:
    note.show()
```

### 실행 결과

```
클래스
객체를 만들기 위한 설계도
캡슐화
객체의 내부 정보 관리
객체의 협력
객체 간 역할 분담
상속
기존 클래스의 기능 재사용
```

### 코드 설명

- StudyNote: 학습 내용을 관리하는 클래스
- title: 학습 주제
- content: 학습 내용
- show(): 학습 내용을 출력하는 메서드
- notes: 학습 내용 객체들을 저장하는 리스트
- for: 각 객체의 메서드를 순서대로 호출하는 반복문

### 개선 내용

기존 StudyNote 클래스에 입력값 검사 기능을 추가하였다.

또한 Portfolio 클래스를 만들어 여러 학습 내용 객체를
관리하고 Markdown 파일을 자동으로 생성하도록 개선하였다.

[개선한 Python 코드](https://github.com/disturb13-colab/portfolio-oop/blob/main/portfolio.py)

### 학습 소감

하나의 클래스로 여러 객체를 생성하고 각각의 객체에
서로 다른 정보를 저장할 수 있다는 것을 학습하였다.

이번 개선 과제를 통해 여러 객체가 각자의 역할을 담당하고
서로 협력하여 하나의 기능을 수행할 수 있다는 것을 학습하였다.

---

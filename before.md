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

### Chapter 01. 클래스와 객체

클래스는 객체를 만들기 위한 설계도이며, 객체는 자신만의 상태와 행동을 가진다.

### Chapter 02. 캡슐화와 불변식

캡슐화는 객체의 내부 정보와 동작을 함께 관리하는 개념이다.
불변식은 객체가 유효한 상태를 유지하기 위해 지켜야 하는 조건이다.

### Chapter 03. 객체의 협력

여러 객체가 각자의 역할과 책임을 가지고 서로 협력하여 기능을 수행한다.

### Chapter 04. 상속과 동적 바인딩

기존 클래스의 기능을 재사용하고 확장할 수 있다.
같은 메서드를 호출해도 실제 객체에 따라 다른 동작을 수행할 수 있다.

---

## 4. Python Practice

객체지향 프로그래밍을 활용하여 학습 내용을 관리하는 간단한 코드를 작성하였다.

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

### 학습 소감

하나의 클래스로 여러 객체를 생성하고 각각의 객체에 서로 다른 정보를 저장할 수 있다는 것을 학습하였다.

또한 리스트와 반복문을 활용하여 여러 객체의 정보를 효율적으로 출력할 수 있도록 구성하였다.

---

## 5. My Goal

수학과 프로그래밍을 함께 공부하며
문제 해결 능력을 향상시키고 싶습니다.

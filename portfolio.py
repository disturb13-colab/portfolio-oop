class StudyNote:
    def __init__(self, title, content):
        if title.strip() == "" or content.strip() == "":
            raise ValueError("제목과 내용을 입력하세요.")

        self.title = title
        self.content = content

    def show(self):
        return "## " + self.title + "\n" + self.content


class Portfolio:
    def __init__(self):
        self.notes = []

    def add(self, note):
        self.notes.append(note)

    def save(self):
        with open("study.md", "w", encoding="utf-8") as f:
            f.write("# OOP Study\n\n")

            for note in self.notes:
                f.write(note.show() + "\n\n")


portfolio = Portfolio()

portfolio.add(StudyNote(
    "Chapter 01. 클래스와 객체",
    "클래스는 객체를 만들기 위한 설계도이며, 객체는 자신만의 상태와 행동을 가진다."
))

portfolio.add(StudyNote(
    "Chapter 02. 캡슐화와 불변식",
    "캡슐화는 객체의 내부 정보와 동작을 함께 관리하는 개념이다. 불변식은 객체가 유효한 상태를 유지하기 위해 지켜야 하는 조건이다."
))

portfolio.add(StudyNote(
    "Chapter 03. 객체의 협력",
    "여러 객체가 각자의 역할과 책임을 가지고 서로 협력하여 기능을 수행한다."
))

portfolio.add(StudyNote(
    "Chapter 04. 상속과 동적 바인딩",
    "기존 클래스의 기능을 재사용하고 확장할 수 있다. 같은 메서드를 호출해도 실제 객체에 따라 다른 동작을 수행할 수 있다."
))

portfolio.save()

print("학습 내용 페이지 생성 완료")

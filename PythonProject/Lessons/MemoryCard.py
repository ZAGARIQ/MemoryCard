from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QHBoxLayout, QVBoxLayout,
    QGroupBox, QRadioButton, QPushButton, QLabel
)
from random import shuffle

app = QApplication([])


class Question:
    def __init__(self, question, right_answer, wrong_answers):
        self.question = question
        self.right_answer = right_answer
        self.wrong_answers = wrong_answers


questions = [
    Question("Як буде «будинок» англійською мовою?", "house", ["chair", "tree", "monkey"]),
    Question("Як буде «стіл» англійською мовою?", "table", ["dog", "book", "window"]),
    Question("Як буде «книга» англійською мовою?", "book", ["pen", "paper", "car"]),
    Question("Як буде «будинок» англійською мовою?", "house", ["chair", "tree", "monkey"]),
    Question("Як буде «стіл» англійською мовою?", "table", ["dog", "book", "window"]),
    Question("Як буде «книга» англійською мовою?", "book", ["pen", "paper", "car"]),
    Question("Як буде «сонце» англійською мовою?", "sun", ["moon", "star", "sky"]),
    Question("Як буде «місяць» англійською мовою?", "moon", ["sun", "star", "cloud"]),
    Question("Як буде «вода» англійською мовою?", "water", ["milk", "juice", "wine"]),
    Question("Як буде «яблуко» англійською мовою?", "apple", ["banana", "pear", "orange"]),
    Question("Як буде «квіти» англійською мовою?", "flowers", ["trees", "bush", "grass"]),
    Question("Як буде «кіт» англійською мовою?", "cat", ["dog", "mouse", "bird"]),
    Question("Як буде «собака» англійською мовою?", "dog", ["cat", "rabbit", "horse"]),
    Question("Як буде «машина» англійською мовою?", "car", ["bus", "bike", "train"]),
    Question("Як буде «літак» англійською мовою?", "plane", ["boat", "car", "bike"]),
    Question("Як буде «птах» англійською мовою?", "bird", ["fish", "cat", "dog"]),
    Question("Як буде «риба» англійською мовою?", "fish", ["bird", "cat", "dog"]),
    Question("Як буде «дерево» англійською мовою?", "tree", ["flower", "bush", "grass"]),
    Question("Як буде «молоко» англійською мовою?", "milk", ["water", "juice", "tea"]),
    Question("Як буде «чай» англійською мовою?", "tea", ["coffee", "milk", "water"]),
    Question("Як буде «кава» англійською мовою?", "coffee", ["tea", "juice", "milk"]),
    Question("Як буде «двері» англійською мовою?", "door", ["window", "wall", "roof"]),
    Question("Як буде «вікно» англійською мовою?", "window", ["door", "roof", "floor"]),
    Question("Як буде «дорога» англійською мовою?", "road", ["river", "street", "path"]),
    Question("Як буде «вулиця» англійською мовою?", "street", ["road", "path", "river"]),
    Question("Як буде «школа» англійською мовою?", "school", ["office", "home", "hospital"]),
    Question("Як буде «лікарня» англійською мовою?", "hospital", ["school", "office", "home"]),
    Question("Як буде «клас» англійською мовою?", "class", ["room", "group", "team"]),
    Question("Як буде «ручка» англійською мовою?", "pen", ["pencil", "book", "paper"]),
    Question("Як буде «олівець» англійською мовою?", "pencil", ["pen", "book", "paper"]),
    Question("Як буде «зошит» англійською мовою?", "notebook", ["book", "paper", "pencil"]),
    Question("Як буде «годинник» англійською мовою?", "clock", ["watch", "time", "calendar"]),
    Question("Як буде «годинник наручний» англійською мовою?", "watch", ["clock", "time", "calendar"]),
    Question("Як буде «червоний» англійською мовою?", "red", ["blue", "green", "yellow"]),
    Question("Як буде «синій» англійською мовою?", "blue", ["red", "green", "yellow"]),
    Question("Як буде «зелений» англійською мовою?", "green", ["red", "blue", "yellow"]),
    Question("Як буде «жовтий» англійською мовою?", "yellow", ["red", "green", "blue"]),
    Question("Як буде «чорний» англійською мовою?", "black", ["white", "gray", "brown"]),
    Question("Як буде «білий» англійською мовою?", "white", ["black", "gray", "brown"]),
    Question("Як буде «сірий» англійською мовою?", "gray", ["black", "white", "brown"]),
    Question("Як буде «коричневий» англійською мовою?", "brown", ["black", "white", "gray"]),
    Question("Як буде «кільце» англійською мовою?", "ring", ["necklace", "bracelet", "earring"]),
    Question("Як буде «намисто» англійською мовою?", "necklace", ["ring", "bracelet", "earring"]),
    Question("Як буде «браслет» англійською мовою?", "bracelet", ["ring", "necklace", "earring"]),
    Question("Як буде «сережки» англійською мовою?", "earring", ["ring", "necklace", "bracelet"]),
    Question("Як буде «шапка» англійською мовою?", "hat", ["cap", "scarf", "gloves"]),
    Question("Як буде «шарф» англійською мовою?", "scarf", ["hat", "gloves", "cap"]),
    Question("Як буде «рукавички» англійською мовою?", "gloves", ["hat", "scarf", "cap"]),
    Question("Як буде «капелюх» англійською мовою?", "cap", ["hat", "scarf", "gloves"]),
    Question("Як буде «сніг» англійською мовою?", "snow", ["rain", "ice", "cloud"]),
    Question("Як буде «дощ» англійською мовою?", "rain", ["snow", "cloud", "ice"]),
    Question("Як буде «хмара» англійською мовою?", "cloud", ["rain", "snow", "sun"]),
    Question("Як буде «сонце» англійською мовою?", "sun", ["moon", "star", "cloud"]),
    Question("Як буде «місяць» англійською мовою?", "moon", ["sun", "star", "cloud"]),
    Question("Як буде «зірка» англійською мовою?", "star", ["moon", "sun", "cloud"]),
    Question("Як буде «небо» англійською мовою?", "sky", ["cloud", "sun", "moon"]),
    Question("Як буде «гірка» англійською мовою?", "hill", ["mountain", "valley", "tree"]),
    Question("Як буде «гора» англійською мовою?", "mountain", ["hill", "valley", "tree"]),
    Question("Як буде «долина» англійською мовою?", "valley", ["hill", "mountain", "river"]),
    Question("Як буде «річка» англійською мовою?", "river", ["lake", "sea", "valley"]),
    Question("Як буде «озеро» англійською мовою?", "lake", ["river", "sea", "pond"]),
    Question("Як буде «море» англійською мовою?", "sea", ["lake", "river", "ocean"]),
    Question("Як буде «океан» англійською мовою?", "ocean", ["sea", "lake", "river"]),
    Question("Як буде «квітка» англійською мовою?", "flower", ["tree", "bush", "grass"]),
    Question("Як буде «кущ» англійською мовою?", "bush", ["tree", "flower", "grass"]),
    Question("Як буде «трава» англійською мовою?", "grass", ["flower", "tree", "bush"]),
    Question("Як буде «лист» англійською мовою?", "leaf", ["tree", "flower", "grass"]),
    Question("Як буде «корінь» англійською мовою?", "root", ["branch", "leaf", "stem"]),
    Question("Як буде «гілка» англійською мовою?", "branch", ["root", "leaf", "stem"]),
    Question("Як буде «стебло» англійською мовою?", "stem", ["root", "leaf", "branch"]),
    Question("Як буде «фрукт» англійською мовою?", "fruit", ["vegetable", "flower", "leaf"]),
    Question("Як буде «овоч» англійською мовою?", "vegetable", ["fruit", "flower", "leaf"]),
    Question("Як буде «собака» англійською мовою?", "dog", ["cat", "rabbit", "bird"]),
    Question("Як буде «кіт» англійською мовою?", "cat", ["dog", "rabbit", "mouse"]),
    Question("Як буде «зайчик» англійською мовою?", "rabbit", ["dog", "cat", "mouse"]),
    Question("Як буде «пташка» англійською мовою?", "bird", ["dog", "cat", "fish"]),
    Question("Як буде «риба» англійською мовою?", "fish", ["dog", "cat", "bird"]),
    Question("Як буде «кінь» англійською мовою?", "horse", ["cow", "dog", "sheep"]),
    Question("Як буде «корова» англійською мовою?", "cow", ["horse", "sheep", "goat"]),
    Question("Як буде «вівця» англійською мовою?", "sheep", ["cow", "horse", "goat"]),
    Question("Як буде «козел» англійською мовою?", "goat", ["sheep", "cow", "horse"]),
    Question("Як буде «двері» англійською мовою?", "door", ["window", "roof", "wall"]),
    Question("Як буде «вікно» англійською мовою?", "window", ["door", "roof", "floor"]),
    Question("Як буде «дах» англійською мовою?", "roof", ["wall", "floor", "door"]),
    Question("Як буде «стіна» англійською мовою?", "wall", ["roof", "floor", "door"]),
    Question("Як буде «підлога» англійською мовою?", "floor", ["roof", "wall", "ceiling"]),
    Question("Як буде «стеля» англійською мовою?", "ceiling", ["floor", "wall", "roof"]),
    Question("Як буде «ліжко» англійською мовою?", "bed", ["sofa", "chair", "table"]),
    Question("Як буде «диван» англійською мовою?", "sofa", ["bed", "chair", "table"]),
    Question("Як буде «стілець» англійською мовою?", "chair", ["sofa", "bed", "table"]),
    Question("Як буде «стіл» англійською мовою?", "table", ["chair", "sofa", "bed"])
    ,
]


while len(questions) < 103:
    questions.append(questions[len(questions) % 5])

shuffle(questions)

current_question_index = 0
correct_count = 0
wrong_count = 0


window = QWidget()
window.setWindowTitle('Memory Card')

btn_OK = QPushButton('Відповідь')
lb_Question = QLabel('')


RadioGroupBox = QGroupBox("Варіанти відповідей")

rbtn_1 = QRadioButton()
rbtn_2 = QRadioButton()
rbtn_3 = QRadioButton()
rbtn_4 = QRadioButton()

answers = [rbtn_1, rbtn_2, rbtn_3, rbtn_4]

layout_ans1 = QHBoxLayout()
layout_ans2 = QVBoxLayout()
layout_ans3 = QVBoxLayout()

layout_ans2.addWidget(rbtn_1)
layout_ans2.addWidget(rbtn_2)
layout_ans3.addWidget(rbtn_3)
layout_ans3.addWidget(rbtn_4)

layout_ans1.addLayout(layout_ans2)
layout_ans1.addLayout(layout_ans3)
RadioGroupBox.setLayout(layout_ans1)


AnsGroupBox = QGroupBox("Результат")
lb_Result = QLabel('')
lb_Correct = QLabel('')

layout_res = QVBoxLayout()
layout_res.addWidget(lb_Result, alignment=Qt.AlignCenter)
layout_res.addWidget(lb_Correct, alignment=Qt.AlignCenter)
AnsGroupBox.setLayout(layout_res)
AnsGroupBox.hide()


layout_line1 = QHBoxLayout()
layout_line2 = QHBoxLayout()
layout_line3 = QHBoxLayout()

layout_line1.addWidget(lb_Question, alignment=Qt.AlignCenter)
layout_line2.addWidget(RadioGroupBox)
layout_line2.addWidget(AnsGroupBox)

layout_line3.addStretch(1)
layout_line3.addWidget(btn_OK, stretch=6)
layout_line3.addStretch(1)

layout_card = QVBoxLayout()
layout_card.addLayout(layout_line1, stretch=8)
layout_card.addLayout(layout_line2, stretch=10)
layout_card.addStretch(1)
layout_card.addLayout(layout_line3, stretch=7)
layout_card.addStretch(1)


def ask(q: Question):
    lb_Question.setText(q.question)

    shuffle(answers)

    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong_answers[0])
    answers[2].setText(q.wrong_answers[1])
    answers[3].setText(q.wrong_answers[2])

    lb_Correct.setText("Правильна відповідь: " + q.right_answer)

    for rb in answers:
        rb.setAutoExclusive(False)
        rb.setChecked(False)
        rb.setAutoExclusive(True)

    AnsGroupBox.hide()
    RadioGroupBox.show()
    btn_OK.setText("Відповідь")


def show_correct(text):
    lb_Result.setText(text)
    RadioGroupBox.hide()
    AnsGroupBox.show()
    btn_OK.setText("Наступне питання")


def check_answer():
    global correct_count, wrong_count
    if answers[0].isChecked():
        correct_count += 1
        show_correct("Правильно")
    else:
        wrong_count += 1
        show_correct("Неправильно")


def start_test():
    global current_question_index

    if btn_OK.text() == "Відповідь":
        check_answer()
    else:
        current_question_index += 1
        if current_question_index >= len(questions):
            RadioGroupBox.hide()
            AnsGroupBox.hide()
            lb_Question.setText(
                f"Тест завершено!\n"
                f"Правильні: {correct_count}\n"
                f"Неправильні: {wrong_count}"
            )
            btn_OK.hide()
        else:
            ask(questions[current_question_index])


btn_OK.clicked.connect(start_test)


ask(questions[current_question_index])

window.setLayout(layout_card)
window.show()
app.exec()
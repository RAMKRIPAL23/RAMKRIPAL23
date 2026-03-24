import sys
from PyQt5 import QtWidgets, QtCore, QtGui
import requests

class ChatBubble(QtWidgets.QFrame):
    def __init__(self, text, is_user=True):
        super().__init__()

        self.setStyleSheet("background-color: #2E3440; border: none;")
        self.setMinimumWidth(250)
        self.setMaximumWidth(350)

        layout = QtWidgets.QVBoxLayout(self)
        layout.setAlignment(QtCore.Qt.AlignLeft if is_user else QtCore.Qt.AlignRight)

        label = QtWidgets.QLabel(text)
        label.setWordWrap(True)
        label.setStyleSheet("color: white;")
        layout.addWidget(label)

class ChatWindow(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("AI Coding Assistant")
        self.setGeometry(100, 100, 400, 600)

        self.layout = QtWidgets.QVBoxLayout(self)
        self.layout.setAlignment(QtCore.Qt.AlignTop)

        self.chat_area = QtWidgets.QScrollArea()
        self.chat_area.setWidgetResizable(True)
        self.chat_area.setStyleSheet("background-color: #3b4252;")

        self.chat_content = QtWidgets.QVBoxLayout()
        self.chat_widget = QtWidgets.QWidget()
        self.chat_widget.setLayout(self.chat_content)
        self.chat_area.setWidget(self.chat_widget)

        self.input_box = QtWidgets.QLineEdit(self)
        self.input_box.setPlaceholderText("Type your message...")
        self.input_box.returnPressed.connect(self.send_message)

        self.layout.addWidget(self.chat_area)
        self.layout.addWidget(self.input_box)

        self.show()

    def send_message(self):
        user_text = self.input_box.text()
        self.add_chat_bubble(user_text, is_user=True)
        self.input_box.clear()
        self.fetch_ai_response(user_text)

    def add_chat_bubble(self, text, is_user=True):
        bubble = ChatBubble(text, is_user)
        self.chat_content.addWidget(bubble)
        self.chat_area.verticalScrollBar().setValue(self.chat_area.verticalScrollBar().maximum())

    def fetch_ai_response(self, user_text):
        threading.Thread(target=self.get_response, args=(user_text,)).start()

    def get_response(self, user_text):
        try:
            response = requests.post("https://api.openrouter.ai/v1/chat", json={"prompt": user_text})
            response_data = response.json()
            ai_text = response_data.get('response', 'Sorry, I did not understand that.')
            self.add_chat_bubble(ai_text, is_user=False)
        except Exception as e:
            self.add_chat_bubble("Error: " + str(e), is_user=False)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle('Fusion')
    window = ChatWindow()
    sys.exit(app.exec_())
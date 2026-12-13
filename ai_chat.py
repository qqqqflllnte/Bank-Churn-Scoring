from Ui.ai_chat_ui import Ui_AiChat
from PySide6.QtWidgets import QWidget, QListWidgetItem, QListWidget
from PySide6.QtCore import Qt
from ai_assistant import AIAssistant
from chat_worker import ChatWorker


class UiChat(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_AiChat()
        self.ui.setupUi(self)
        self.assistant = AIAssistant()
        self.setWindowTitle("ИИ-Ассистент")
        self.ui.listWidget.setWordWrap(True)            
        self.ui.listWidget.setResizeMode(QListWidget.ResizeMode.Adjust)

        self.thinking_item = None
        
        self.ui.sendmsgbtn.clicked.connect(self.send_message)
        self.ui.inputmsg.returnPressed.connect(self.send_message)

    def send_message(self):
        text = self.ui.inputmsg.text().strip()
        if not text:
            return

        self.ui.inputmsg.clear()
        self.ui.inputmsg.setEnabled(False)
        self.ui.sendmsgbtn.setEnabled(False)
        
        user_item = QListWidgetItem(f"👤 Вы: {text}")
        user_item.setTextAlignment(Qt.AlignRight)
        self.ui.listWidget.addItem(user_item)
        
        self.thinking_item = QListWidgetItem("🤖 Ассистент думает...")
        self.thinking_item.setForeground(Qt.gray)
        self.ui.listWidget.addItem(self.thinking_item)
        
        self.ui.listWidget.scrollToBottom()
        
        self.worker = ChatWorker(self.assistant, text)
        self.worker.answer_ready.connect(self.show_answer)
        self.worker.finished.connect(self.unlock_ui)
        self.worker.start()

    def show_answer(self, answer: str):
        if self.thinking_item is not None:
            row = self.ui.listWidget.row(self.thinking_item)
            self.ui.listWidget.takeItem(row)
            self.thinking_item = None
        ai_item = QListWidgetItem(f"🤖 Ассистент: {answer}")
        self.ui.listWidget.addItem(ai_item)
        
        self.ui.listWidget.scrollToBottom()

    def unlock_ui(self):
        self.ui.inputmsg.setEnabled(True)
        self.ui.sendmsgbtn.setEnabled(True)
        self.ui.inputmsg.setFocus()
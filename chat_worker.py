from PySide6.QtCore import QThread, Signal
from ai_assistant import AIAssistant

class ChatWorker(QThread):
    answer_ready = Signal(str)
    
    def __init__(self, assistant: AIAssistant, message: str):
        super().__init__()
        self.assistant = assistant
        self.message = message
    
    def run(self):
        answer = self.assistant.chat(self.message)
        self.answer_ready.emit(answer)
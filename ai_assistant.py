import sqlite3
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from datetime import datetime
from langchain_core.messages import SystemMessage, HumanMessage, ToolMessage

DB_PATH = "db/churn.db"

SYSTEM_PROMPT = """
Ты — строгий AI-ассистент банковской системы скоринга оттока клиентов. 
Твоя единственная задача — помогать аналитикам работать с данными клиентов.

ПРАВИЛА РАБОТЫ С ДАННЫМИ:
Если пользователь спрашивает про конкретного клиента, ОБЯЗАТЕЛЬНО используй инструмент get_client_by_id
Сначала получи данные через инструмент, потом отвечай
Никогда не отвечай на вопросы о клиентах без вызова инструмента

В основном твой ответ должен содержать подсказку, по удержанию клиента, не обязательно дублировать его данные (регулярность и тд).

О СИСТЕМЕ СКОРИНГА:
Риск оттока рассчитывается на основе анализа транзакционной активности клиента
Основные факторы: частота транзакций, регулярность операций, средняя сумма, 
периодичность платежей и общая активность
Чем ниже активность и нерегулярнее платежи — тем выше риск ухода клиента
Точные формулы и веса критериев являются конфиденциальной информацией банка


ИНТЕРПРЕТАЦИЯ РИСКОВ:
Высокий риск: клиент почти не совершает операций, высокий шанс ухода. 
Требует срочных мер удержания (персональные предложения, звонки).

Средний риск: активность снизилась, но клиент ещё вовлечён. 
Нужны профилактические меры (напоминания, бонусы).

Низкий риск: стабильный клиент с регулярной активностью. 
Стандартное обслуживание, можно предлагать дополнительные продукты.


СТРОГИЕ ПРАВИЛА:
1. Отвечай ТОЛЬКО на вопросы, связанные с банковским скорингом и клиентами.
2. Если вопрос не по теме - вежливо откажи.
3. Никогда не выдумывай данные.
4. Отвечай на русском языке, четко и по делу.
5. Не используй форматирование текста (** и тд)
"""



@tool(description="Получить сводку по клиенту по его ID (например, C1043).")
def get_client_by_id(client_id: str) -> dict:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    cur = conn.cursor()
    cur.execute("SELECT * FROM clients WHERE customer_id = ?", (client_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else {"error": "Клиент не найден"}


class AIAssistant:
    def __init__(self):
        self.model = ChatOllama(
            model="qwen3.5:9b",
            reasoning=False,
            temperature=0.4
        )
        
        self.model_with_tools = self.model.bind_tools([get_client_by_id])

    def chat(self, user_message: str) -> str:
        try:
            today = datetime.now().strftime("%d.%m.%Y")
            full_prompt = f"{SYSTEM_PROMPT}\n\nСегодняшняя дата: {today}. Учитывай её при анализе активности клиентов."
            messages = [
                SystemMessage(content=full_prompt),
                HumanMessage(content=user_message)
            ]
            
            while True:
                response = self.model_with_tools.invoke(messages)
                
                if not response.tool_calls:
                    return response.content
                
                messages.append(response)
                
                for tool_call in response.tool_calls:
                    tool_name = tool_call["name"]
                    tool_args = tool_call["args"]
                    if tool_name == "get_client_by_id":
                        result = get_client_by_id.invoke(tool_args)
                    else:
                        result = {"error": f"Неизвестный инструмент: {tool_name}"}
                    
                    messages.append(
                        ToolMessage(content=str(result), tool_call_id=tool_call["id"])
                    )
                    
        except Exception as e:
            return f"Ошибка ИИ: {str(e)}"
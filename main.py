# Chat GPT dan token olib , konsolda ishledigan chat qiling . Ya'ni istalgan ma'lumotni 
# qidirsayiz, chat gptdan qaytgan malumot bolsin. Python faylni run qilganimizda 
# inputda bizdan narsa so'raydi. Biz "Amir Temur kim?" yoki "Who is Amir Temur?" 
# yozganimizda, chatGPT dan ma'lumot olib kelsin. OpenAI token olishimiz kerak bo'ladi.
# Biz request yuborishimiz uchun chatGPT ni tekin versiyasidan foydalanishimiz kerak.
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url = "https://openrouter.ai/api/v1", # openai.com bilan ishlamadi, limitim tugagan ekan
    api_key = os.getenv("OPENROUTER_API_KEY")
)

while True:
    question = input("You: ")

    if question.lower() == "exit":
        print("ChatGPT dasturi to'xtatildi.")
        break
    
    answer = client.chat.completions.create(
        model = "gpt-3.5-turbo",
        messages = [
            {"role": "user", "content": question}
        ]
    )

    print("ChatGPT: ", answer.choices[0].message.content)

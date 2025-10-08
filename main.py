import time
import os
import requests
import speech_recognition as sr # розпізнавання голосу
from charset_normalizer import detect
from gtts import gTTS # озвучка
import tempfile
import platform
import subprocess
from datetime import datetime
import random
import json
from langdetect import detect
import dotenv

dotenv.load_dotenv()

FILE_NAME = "jarvis_log.json"

def get_current_time():
    return f"Зараз {datetime.now().strftime('%H:%M')}"

def get_current_date():
    return f"Сьогодні {datetime.now().strftime('%d.%m.%Y')}"

def get_daily_advice():
    advices = ["Відпочинь!", "Відклади усі проблеми на другий план та розслабся", "Треба гарненько поїсти :)", "Вийди на свіже повітря"]
    return random.choice(advices)

# --- Конфігурація
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise RuntimeError('GROQ_API_KEY is not set')

MODEL = "llama-3.3-70b-versatile"
GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"

def detect_language(text):
     try:
         lang = detect(text)
         return "uk" if lang == "uk" else "en"
     except:
         return "uk"

def play_audio(path):
    system = platform.system()
    try:
        if system == "Darwin":
            subprocess.run(['afplay', path])
        elif system == "Windows":
            os.startfile(path)
        else:
            subprocess.run(["mpg123", path])

    except Exception as e:
        print(f"Error playing audio: {e}")

def listen_ukrainian(timeout = 5, phrase_time_limit = 20):
    r = sr.Recognizer() # розпізнавач мови

    # підключення мікрофону
    with sr.Microphone() as source:
        print("Говори щось українською!")

        r.adjust_for_ambient_noise(source, duration=0.8)
        try:
            audio = r.listen(source, timeout = timeout, phrase_time_limit = phrase_time_limit)
        except sr.WaitTimeoutError as e:
            print("Нічого не почув!")

    try:
        text = r.recognize_google(audio, language = "uk-UA")
        print(f"Ти сказав: {text}")
        return text
    except Exception as e:
        print(f"Не вдалося розпізнати! Ймовірна помилка: {e}")
    return None

def ask_groq(prompt = "Тест", system="Ти - розумний і доброзвичливий у спілкуванні український асистент. Відповідай коротко і просто."):
    headers = {
        'Authorization': f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    payload = {
        "model": MODEL,
        "messages": [
            {
                "role": "system",
                "content": system
            }
        ] + prompt,
        "temperature": 0.7, # варіативність
        "max_tokens": 500,
        "stream": False
    }

    try:
        response = requests.post(GROQ_URL, headers=headers, json=payload)
        if response.status_code != 200:
            print(f"Сталася помилка: {response.status_code} {response.text}")
            return "Вибач, сталася помилка!"
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        print(f"Помилка при запиті: {e}")
        return "Вибач, сталася помилка!"

def speak(text, lang="uk", slow=False):
    if not text:
        return

    try:
        tts = gTTS(text=text, lang=lang, slow=slow)
        with tempfile.NamedTemporaryFile(suffix=".mp3", delete=False) as fp:
            path = fp.name

        tts.save(path)
        play_audio(path)

        os.remove(path)
    except Exception as e:
        print(f"Не вдалося озвучити: {e}")

def log_conversation(user_text, assistant_text):
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        entry = {
        "timestamp": datetime.now().isoformat(),
        "user": user_text,
        "assistant": assistant_text
        }
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")


def get_conversation_history():
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        lines = f.readlines()

        if not lines:
            return "Історія розмов ще порожня."

        formatted_history = ["Ось останні записи з нашої розмови:"]

        for line in lines[-3:]:
            try:
                entry = json.loads(line)
                formatted_history.append(f"Ви запитали: {entry['user']}. Я відповів: {entry['assistant']}")
            except json.JSONDecodeError:
                continue

        return "\n".join(formatted_history)

def main():

    conversation_history = []
    print("Привіт! Мене звати Джарвіс! Питай!")
    while True:
        query = listen_ukrainian()
        if not query:
            continue
        print("Думаю...")

        if query.lower().strip() in ['вийти', "дякую", "завершити"]:
            print("бувай")
            speak("бувай")
            break

        COMMANDS = {
            "яка година": get_current_time(),
            "яка дата": get_current_date(),
            "анекдот": "Знайшов єврей гаманець, а там не вистачає",
            "порада дня": get_daily_advice(),
            "покажи історію": get_conversation_history(),
        }

        if query.lower() in COMMANDS:
            answer = COMMANDS[query.lower()]
            print(f"Відповідь: {answer}")
            speak(answer)
            time.sleep(5)
            continue


        conversation_history.append({"role": "user", "content": query})
        answer = ask_groq(conversation_history[-10:])
        conversation_history.append({"role": "assistant", "content": answer})

        print(f"Відповідь: {answer}")
        speak(answer)
        time.sleep(5)

        log_conversation(query, answer)

if __name__ == "__main__":
    main()
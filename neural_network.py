import re

# Получаем текст
text = input("Введите текст: ")
# Ищем числа
numbers = re.findall(r'\d+', text)

# Выводим результат
print("найденные числа:")

if numbers:
  for number in numbers:
    print(number)
else:
  print("Чисел не найдено.")
---------------------------------------------------------------------------
KeyboardInterrupt                         Traceback (most recent call last)
/tmp/ipykernel_1478/1883171280.py in <cell line: 0>()
      2 
      3 # Получаем текст
----> 4 text = input("Введите текст: ")
      5 # Ищем числа
      6 numbers = re.findall(r'\d+', text)

1 frames/usr/local/lib/python3.13/dist-packages/ipykernel/kernelbase.py in raw_input(self, prompt)
   1175                 "raw_input was called, but this frontend does not support input requests."
   1176             )
-> 1177         return self._input_request(
   1178             str(prompt),
   1179             self._parent_ident["shell"],

/usr/local/lib/python3.13/dist-packages/ipykernel/kernelbase.py in _input_request(self, prompt, ident, parent, password)
   1217             except KeyboardInterrupt:
   1218                 # re-raise KeyboardInterrupt, to truncate traceback
-> 1219                 raise KeyboardInterrupt("Interrupted by user") from None
   1220             except Exception:
   1221                 self.log.warning("Invalid Message:", exc_info=True)

KeyboardInterrupt: Interrupted by user
# 1. Подключаем библиотеки
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.neural_network import MLPClassifier

# 2.Примеры для обучения
texts = [
    "123","456","2026","78",
    "привет","школа","собака",
  "машина",
      "55", "999", "компьютер", "яблоко"
]

# 3.Ответы: 1 - число, 0 - нечисло
labels = [1,1,1,1,0,0,0,0,1,1,0,0]



# 4.Преобразуем текст в данные
vectorizer = CountVectorizer(analyzer="char")
X = vectorizer.fit_transform(texts)

# 5.Создаем нейросеть
model = MLPClassifier(
    hidden_layer_sizes=(16,),
    max_iter=1000,
    random_state=42
)

# 6.Обучаем нейросеть
model.fit(X, labels)

# 7.Выводим результат
print("Нейросеть успешно обучена!")
import gradio as gr

# Функция распознования
def recognize(word):
  if not word or not word.strip():
      return "Введите текст или число!"

      data = vectorizer.transform([word])
      result = model.predict(data)

      if result[0] == 1:
       return "Это число!"
  else:
        return "Это не число!"

  # Создаем приложение
  demo = gr.interface(
      fn=recognize,
      inputs=gr.Textbox(label="Введите слово или число"),

    Outputs=gr.Textbox(label="Результат"),
       title="DigitReader",
       description="Нейросеть для распознования чисел"
  )

  # Запускаем приложение
  demo.launch(share=True)
  Requirement already satisfied: gradio in /usr/local/lib/python3.13/dist-packages (6.31.0)
Requirement already satisfied: anyio<5.0,>=3.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (4.16.0)
Requirement already satisfied: audioop-lts<=0.2.2 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.2.2)
Requirement already satisfied: brotli>=1.2.1 in /usr/local/lib/python3.13/dist-packages (from gradio) (1.2.1)
Requirement already satisfied: fastapi<1.0,>=0.115.2 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.141.1)
Requirement already satisfied: gradio-client==2.7.2 in /usr/local/lib/python3.13/dist-packages (from gradio) (2.7.2)
Requirement already satisfied: groovy~=0.1 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.1.2)
Requirement already satisfied: hf-gradio<1.0,>=0.4.1 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.4.1)
Requirement already satisfied: httpx<1.0,>=0.24.1 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.28.1)
Requirement already satisfied: huggingface-hub<3.0,>=1.16.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (1.33.0)
Requirement already satisfied: jinja2<4.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (3.1.6)
Requirement already satisfied: markupsafe<4.0,>=2.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (3.0.4)
Requirement already satisfied: numpy<3.0,>=1.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (2.4.6)
Requirement already satisfied: orjson~=3.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (3.13.0)
Requirement already satisfied: packaging in /usr/local/lib/python3.13/dist-packages (from gradio) (26.3)
Requirement already satisfied: pandas<4.0,>=1.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (2.2.3)
Requirement already satisfied: pillow<13.0,>=8.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (11.3.0)
Requirement already satisfied: pydantic<=3.0,>=2.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (2.14.2)
Requirement already satisfied: pydub<1.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.25.1)
Requirement already satisfied: python-multipart<1.0,>=0.0.18 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.0.33)
Requirement already satisfied: pytz>=2017.2 in /usr/local/lib/python3.13/dist-packages (from gradio) (2025.2)
Requirement already satisfied: pyyaml<7.0,>=5.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (6.0.3)
Requirement already satisfied: safehttpx<0.2.0,>=0.1.7 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.1.7)
Requirement already satisfied: semantic-version~=2.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (2.10.0)
Requirement already satisfied: starlette<2.0,>=1.0.1 in /usr/local/lib/python3.13/dist-packages (from gradio) (1.10.0)
Requirement already satisfied: tomlkit<0.15.0,>=0.12.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.14.0)
Requirement already satisfied: typer<1.0,>=0.12 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.27.3)
Requirement already satisfied: typing-extensions~=4.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (4.16.0)
Requirement already satisfied: uvicorn>=0.14.0 in /usr/local/lib/python3.13/dist-packages (from gradio) (0.54.0)
Requirement already satisfied: fsspec in /usr/local/lib/python3.13/dist-packages (from gradio-client==2.7.2->gradio) (2025.12.0)
Requirement already satisfied: idna>=2.8 in /usr/local/lib/python3.13/dist-packages (from anyio<5.0,>=3.0->gradio) (3.20)
Requirement already satisfied: typing-inspection>=0.4.2 in /usr/local/lib/python3.13/dist-packages (from fastapi<1.0,>=0.115.2->gradio) (0.4.4)
Requirement already satisfied: annotated-doc>=0.0.2 in /usr/local/lib/python3.13/dist-packages (from fastapi<1.0,>=0.115.2->gradio) (0.0.5)
Requirement already satisfied: certifi in /usr/local/lib/python3.13/dist-packages (from httpx<1.0,>=0.24.1->gradio) (2026.10.23)
Requirement already satisfied: httpcore==1.* in /usr/local/lib/python3.13/dist-packages (from httpx<1.0,>=0.24.1->gradio) (1.0.9)
Requirement already satisfied: h11>=0.16 in /usr/local/lib/python3.13/dist-packages (from httpcore==1.*->httpx<1.0,>=0.24.1->gradio) (0.16.0)
Requirement already satisfied: click<9.0.0,>=8.4.2 in /usr/local/lib/python3.13/dist-packages (from huggingface-hub<3.0,>=1.16.0->gradio) (8.5.0)
Requirement already satisfied: filelock>=3.10.0 in /usr/local/lib/python3.13/dist-packages (from huggingface-hub<3.0,>=1.16.0->gradio) (4.2.7)
Requirement already satisfied: hf-xet<2.0.0,>=1.6.0 in /usr/local/lib/python3.13/dist-packages (from huggingface-hub<3.0,>=1.16.0->gradio) (1.8.0)
Requirement already satisfied: tqdm>=4.42.1 in /usr/local/lib/python3.13/dist-packages (from huggingface-hub<3.0,>=1.16.0->gradio) (4.67.3)
Requirement already satisfied: python-dateutil>=2.8.2 in /usr/local/lib/python3.13/dist-packages (from pandas<4.0,>=1.0->gradio) (2.9.0.post0)
Requirement already satisfied: tzdata>=2022.7 in /usr/local/lib/python3.13/dist-packages (from pandas<4.0,>=1.0->gradio) (2026.6)
Requirement already satisfied: annotated-types>=0.6.0 in /usr/local/lib/python3.13/dist-packages (from pydantic<=3.0,>=2.0->gradio) (0.8.0)
Requirement already satisfied: pydantic-core==2.50.2 in /usr/local/lib/python3.13/dist-packages (from pydantic<=3.0,>=2.0->gradio) (2.50.2)
Requirement already satisfied: shellingham>=1.3.0 in /usr/local/lib/python3.13/dist-packages (from typer<1.0,>=0.12->gradio) (1.5.4)
Requirement already satisfied: rich>=13.8.0 in /usr/local/lib/python3.13/dist-packages (from typer<1.0,>=0.12->gradio) (13.9.4)
Requirement already satisfied: six>=1.5 in /usr/local/lib/python3.13/dist-packages (from python-dateutil>=2.8.2->pandas<4.0,>=1.0->gradio) (1.17.0)
Requirement already satisfied: markdown-it-py>=2.2.0 in /usr/local/lib/python3.13/dist-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio) (4.2.0)
Requirement already satisfied: pygments<3.0.0,>=2.13.0 in /usr/local/lib/python3.13/dist-packages (from rich>=13.8.0->typer<1.0,>=0.12->gradio) (2.21.0)
Requirement already satisfied: mdurl~=0.1 in /usr/local/lib/python3.13/dist-packages (from markdown-it-py>=2.2.0->rich>=13.8.0->typer<1.0,>=0.12->gradio) (0.1.2)
# Проверяем нейросеть

word = input("Введите слово или число:")

data = vectorizer.transform([word])

result = model.predict(data)

if result[0]== 1:
    print("Это число!")
else:
  print("Это не число!")
   Введите слово или число:123
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
/tmp/ipykernel_532/2642953480.py in <cell line: 0>()
      3 word = input("Введите слово или число:")
      4 
----> 5 data = vectorizer.transform([word])
      6 
      7 result = model.predict(data)

NameError: name 'vectorizer' is not defined

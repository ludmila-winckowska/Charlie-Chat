from openai import OpenAI #openai это библиотека 
                          # установленная через pip

from personality import PERSONALITY 

from history import save_message #возьми фун-ю из message

client = OpenAI() # имя обьекта, который умеет обращаться к API

previous_response_id = None # создаём переменную, где будем хранить
# ID предыдущего ответа GPT-4o

while True:
    user_message = input("Ты: ")
    save_message("user", user_message) 
    response = client.responses.create(#клиент,создай запрос к модели
        model="gpt-4o",# модель 4о
        instructions=PERSONALITY, 
        previous_response_id=previous_response_id,
        input=user_message # останавливает программу и 
                           # ждёт пока я напишу
    )

    # принт выводит в терминал, респонс.хранит ответ апи,
    # оутпут. достаёт из ответа именно текст модели
    print("GPT-4o:", response.output_text)
    save_message("assistant", response.output_text) 

    previous_response_id = response.id

    with open("last_response_id.txt", "w") as file:
        file.write(response.id)
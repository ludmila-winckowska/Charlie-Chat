import json 

def save_message(role, content): #сохранить сообщение,role-кто написал, con.-что написал
    message = {"role": role, "content": content} #переменная для rol. и con.
    with open("history.jsonl", "a", encoding="utf-8") as file: #his.j.-файл с истор-й,
        #"a"=append,допис.вконце,а не стирает старое,utf-8-рус. текст,with-сам закр-тфайл
        file.write(json.dumps(message, ensure_ascii=False) + "\n") #превращает в строку,
        #оставл. рус. текст, +"\n"-делает переход на новую стр. после кажд. сообщен.


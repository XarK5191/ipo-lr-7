#2 Вариант Попов
import json


print("start code ...")


with open("dump.json", 'r', encoding='utf-8') as file:
    data = json.load(file)

code = input("Введите номер квалификации: ")
specialty_id = None

for item in data:
    if item.get('model') == 'data.skill' and item.get('fields', {}).get('code') == code:
        specialty_id = item['fields'].get('specialty')
        skill_code = item['fields'].get('code')
        skill_title = item['fields']['title']
        skill_item = item

if specialty_id == None:
    print("=============== Не найдено ===============")
    print("end code ...")
    quit()
for item in data:
    if (item.get('model') == 'data.specialty' and item.get('pk') == specialty_id):
        specialty_code = item['fields'].get('code')
        specialty_title = item['fields']['title']
        education_type = item['fields']['c_type']
        specialty_item = item
        print("=============== Найдено ===============")
        print(f"{specialty_code} >> Специальность \"{specialty_title}\", {education_type}")
        print(f"{code} >> Квалификация \"{skill_title}\"")      
        print("end code ...")
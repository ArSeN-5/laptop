

class Laptop:
    brand = "ASUS"
    model ="ASUS Vivobook S 16 S3607QA_S3607QA"
    cpu ="Snapdragon(R) X - X126100 - Qualcomm(R) Oryon(TM) CPU, 2956 МГц, ядер: 8, логических процессоров: 8"
    ram = "16.0 ГБ"
    storage = "5 ГБ"

    def main(self):
        return f"Модель:{self.model} RAM:{self.ram}"
    def cpu_info(self):
        return f"Процессор:{self.cpu}"
    def storage_info(self):
        return f"Накопитель:{self.storage}"
    def full(self):
        return f"все характеристики: Бкенд:{self.brand} Модель:{self.model} Процессор:{self.cpu} RAM:{self.ram} Накопитель:{self.storage}"

Laptop = Laptop()
print(Laptop.main())
print(Laptop.cpu_info())
print(Laptop.storage_info())
print(Laptop.full())









##################### git правила  для использование

"""
1   гитхабе отрктыть новый репозитории
2  дать соответсвеющии название репозиторию
3 дальше по инструкции для успешного отправление проекта в гитхаб сервер

первый шаг для установки


1 git init
2 git add .  git add . точка это загрузить полность проект все что находится
2 git add название папки или файла который надо загрузить
3 git commit -m "first commit"
4 git branch -M main
 5 git remote add origin https://github.com/ArturUNk2/project_test.git
  6 git push -u origin main
"""












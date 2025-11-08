## Скрипты для электронного дневника
    - fix_marks - принимает на вход имя ученика, заменяет все двойки и тройки на пятёрки
    - remove_chastisements - принимает на вход имя ученика, удаляет все замечания от учителей
    - create_commendation - принимает на вход имя ученика и название предмета, создаёт похвалу со случайным текстом для последнего урока указанного предмета
## Локальный запуск
- Скачать проект [электронного дневника](https://github.com/devmanorg/e-diary/)
- Создать и активировать виртуальное окружение:
```shell
python -m venv venv
source venv/bin/activate
```
- Следовать [инструкции](https://github.com/devmanorg/e-diary/) запуска
- Заполнить бд данными, исходя из [описания](https://github.com/devmanorg/e-diary/?tab=readme-ov-file#%D0%BE%D0%BF%D0%B8%D1%81%D0%B0%D0%BD%D0%B8%D0%B5-%D0%BC%D0%BE%D0%B4%D0%B5%D0%BB%D0%B5%D0%B9) моделей
## Применение
- Скачать файл `scripts.py`, поместить в корневую директорию проекта дневника, рядом с файлом `manage.py` 
- В терминале запустить django-shell:
```shell
python manage.py shell
```
- Запустить нужный скрипт:
```python
import scripts

name = 'Иванов Иван'

scripts.fix_marks(name)
scripts.remove_chastisements(name)
scripts.create_commendation(name, 'Математика')
```
- Перейти на сайт, найти ученика, убедиться что данные изменились
## Цель проекта
Код написан в образовательных целях на онлайн-курсе для веб-разработчиков [dvmn.org](https://dvmn.org/).
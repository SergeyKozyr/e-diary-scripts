from random import choice
from datacenter.models import Mark, Chastisement, Lesson, Commendation, Schoolkid
from logging import getLogger

logger = getLogger(__name__)


COMMENDATIONS: list[str] = [
    "Молодец!",
    "Отлично!",
    "Хорошо!",
    "Гораздо лучше, чем я ожидал!",
    "Ты меня приятно удивил!",
    "Великолепно!",
    "Прекрасно!",
    "Ты меня очень обрадовал!",
    "Именно этого я давно ждал от тебя!",
    "Сказано здорово – просто и ясно!",
    "Ты, как всегда, точен!",
    "Очень хороший ответ!",
    "Талантливо!",
    "Ты сегодня прыгнул выше головы!",
    "Я поражен!",
    "Уже существенно лучше!",
    "Потрясающе!",
    "Замечательно!",
    "Прекрасное начало!",
    "Так держать!",
    "Ты на верном пути!",
    "Здорово!",
    "Это как раз то, что нужно!",
    "Я тобой горжусь!",
    "С каждым разом у тебя получается всё лучше!",
    "Мы с тобой не зря поработали!",
    "Я вижу, как ты стараешься!",
    "Ты растешь над собой!",
    "Ты многое сделал, я это вижу!",
    "Теперь у тебя точно все получится!",
]


def fix_marks(schoolkid_name: str) -> None:
    updated = Mark.objects.filter(schoolkid__full_name__contains=schoolkid_name, points__in=[2, 3]).update(points=5)

    if not updated:
        logger.info(f"Не найдено плохих оценок ученика: {schoolkid_name}")
    else:
        logger.info(f"{updated} плохих оценок заменено на 5")


def remove_chastisements(schoolkid_name: str) -> None:
    deleted, _ = Chastisement.objects.filter(schoolkid__full_name__contains=schoolkid_name).delete()

    if not deleted:
        logger.info(f"Не найдено замечаний ученика: {schoolkid_name}")
    else:
        logger.info(f"Удалено {deleted} замечаний ученика: {schoolkid_name}")


def create_commendation(schoolkid_name: str, subject: str) -> None:
    try:
        schoolkid = Schoolkid.objects.get(full_name__contains=schoolkid_name)
    except Schoolkid.DoesNotExist:
        logger.warning(f"Ученик с именем {schoolkid_name} не найден")
        return None
    except Schoolkid.MultipleObjectsReturned:
        logger.warning(f"Найдено несколько учеников с именем {schoolkid_name}")
        return None

    lesson = (
        Lesson.objects.filter(
            subject__title=subject, group_letter=schoolkid.group_letter, year_of_study=schoolkid.year_of_study
        )
        .order_by("-date")
        .first()
    )

    if not lesson:
        logger.warning(f"Не найден урок по предмету {subject} у ученика {schoolkid_name}")
        return None

    commendation_text = choice(COMMENDATIONS)
    commendation = Commendation.objects.create(
        subject_id=lesson.subject_id,
        text=commendation_text,
        teacher_id=lesson.teacher_id,
        created=lesson.date,
        schoolkid_id=schoolkid.id,
    )
    logger.info(f"Создана запись с похвалой {commendation.text} для ученика {schoolkid_name} по предмету {subject}")

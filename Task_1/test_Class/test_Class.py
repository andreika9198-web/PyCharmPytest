import pytest

def test_01_name(teacher_object):
    assert teacher_object.name == 'test_name'

def test_02_education(teacher_object):
    assert  teacher_object.education == 'test_education'

def test_03_experience(teacher_object):
    assert teacher_object.experience == 'test_experience'

def test_04_experience_setter(teacher_object):
    teacher_object.experience = '55'
    assert  teacher_object.experience == '55'
    teacher_object.experience = '90'
    assert teacher_object.experience == '55'
    with pytest.raises(ValueError):
        teacher_object.experience = "Пять"

def test_05_get_teacher_data(teacher_object):
    expected = 'test_name, образование test_education, опыт работы test_experience года'
    assert teacher_object.get_teacher_data() == expected

def test_06_add_mark(teacher_object):
    result = teacher_object.add_mark('Виктор', '5')
    expected = 'test_name поставил оценку 5 студенту Виктор'
    assert result == expected

def test_07_remove_mark(teacher_object):
    result = teacher_object.remove_mark('Виктор', '5')
    expected = 'test_name удалил оценку 5 студенту Виктор'
    assert result == expected

def test_08_give_a_consultation(teacher_object):
    result = teacher_object.give_a_consultation('8a')
    expected = 'test_name провел консультацию в классе 8a'
    assert result == expected

#Второй класс
def test_09_discipline(discipline_teacher_object):
    assert discipline_teacher_object.discipline == 'test_discipline'

def test_10_job_title(discipline_teacher_object):
    assert discipline_teacher_object.job_title == 'test_job_title'

def test_11_job_title_setter(discipline_teacher_object):
    discipline_teacher_object.job_title = 'Завуч'
    assert discipline_teacher_object.job_title == 'Завуч'
    discipline_teacher_object.job_title = 'Программист'
    assert discipline_teacher_object.job_title == 'Завуч'

def test_12_get_teacher_data(discipline_teacher_object):
    expected = """test_name, образование test_education, опыт работы test_experience года
Предмет test_discipline должность test_job_title"""
    assert discipline_teacher_object.get_teacher_data() == expected

def test_13_add_mark(discipline_teacher_object):
    result = discipline_teacher_object.add_mark('Виктор', '5')
    expected = """test_name поставил оценку 5 студенту Виктор
Предмет: test_discipline"""
    assert result == expected

def test_14_remove_mark(discipline_teacher_object):
    result = discipline_teacher_object.remove_mark('Виктор', '5')
    expected = """test_name удалил оценку 5 студенту Виктор
Предмет: test_discipline"""
    assert result == expected

def test_15_give_a_consultation(discipline_teacher_object):
    result = discipline_teacher_object.give_a_consultation('8a')
    expected = """test_name провел консультацию в классе 8a
По предмету test_discipline как test_job_title"""
    assert result == expected
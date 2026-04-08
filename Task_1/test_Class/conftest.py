import pytest

from Task_1.Class.my_class import Teacher,DisciplineTeacher

@pytest.fixture()
def teacher_object():
    return Teacher('test_name', 'test_education','test_experience') # pragma: no cover

@pytest.fixture()
def discipline_teacher_object():
    return DisciplineTeacher('test_name',
                             'test_education',
                             'test_experience',
                             'test_discipline',
                             'test_job_title')
import pytest

from Task_1.Class.my_class import Teacher,DisciplineTeacher

@pytest.fixture()
def teacher_class():
    return Teacher

@pytest.fixture()
def teacher_object():
    return Teacher('test_name', 'test_education','test_experience')
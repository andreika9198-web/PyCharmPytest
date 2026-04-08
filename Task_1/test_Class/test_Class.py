def test_01_name(teacher_object):
    assert teacher_object.name == 'test_name'

def test_02_education(teacher_object):
    assert  teacher_object.education == 'test_education'

def test_03_experience(teacher_object):
    assert teacher_object.experience == 'test_experience'
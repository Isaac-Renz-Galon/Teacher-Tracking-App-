from add import Subject, Block, Student

# TEST SUBJECT
def test_add_subject():

    subject = Subject("Math", "M101")

    assert subject.subjectName == "Math"
    assert subject.subjectCode == "M101"

# TEST BLOCK
def test_add_block():

    block = Block("BSIT", "1-2")

    assert block.Course == "BSIT"
    assert block.Block_Name == "1-2"

# TEST STUDENT
def test_add_student():

    student = Student("Isaac Galon", "2092121")

    assert student.studentName == "Isaac Galon"
    assert student.studentID == "2092121"
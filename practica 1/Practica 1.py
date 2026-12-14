n=479
hundreds=n//100
tens=(n//10)%10
ones=n%10
digit_sum=hundreds+tens+ones
is_valid=digit_sum%2==0 and digit_sum>10
print(f"Завдання 1: n = {n} => сума = {digit_sum}, is_valid = {is_valid}")
def count_passed(scores):
    passed=0
    for score in scores:
        if score<0 or score>100:
            continue
        if score>=60:
            passed+=1
    return passed
assert count_passed([60,59,100,101,-1])==2
assert count_passed([])==0
example_scores=[95,55,105,74,-5,60]
print(f"Завдання 2: count_passed({example_scores}) => {count_passed(example_scores)}")
class Student:
    def __init__(self, name, score):
        self.name=name
        self.score=score
    def is_passed(self):
        return self.score>=60
    def __str__(self):
        return f"{self.name}: {self.score}"
student=Student("Олена",85)
print(f"Завдання 3: {student} | {student.is_passed()}")

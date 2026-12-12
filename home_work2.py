READ=1
WRITE=2
EXECUTE=4
user_permissions=0
print(user_permissions, bin(user_permissions))
user_permissions=user_permissions | READ | WRITE
print(user_permissions, bin(user_permissions))
can_execute=(user_permissions & EXECUTE) != 0
print(can_execute)
user_permissions=user_permissions & ~WRITE
print(user_permissions, bin(user_permissions))
user_permissions=user_permissions ^ READ
print(user_permissions, bin(user_permissions))
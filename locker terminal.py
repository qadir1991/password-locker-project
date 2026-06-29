import sys,pyperclip
passwords={"email":"qadir@1991","github":"Qadir@1991"}
if len(sys.argv)<2:
    print("copy the password")
    sys.exit()
account=sys.argv[1]
if account in passwords:
    pyperclip.copy(passwords[account])
    print(account+" copied to the clipboard")
else:
    print("account is not found named: "+account)
text=pyperclip.copy()
print(text)
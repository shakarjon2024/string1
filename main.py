# 1 - misol
text = "salom, python, kompyuter"

res = text.title()
print(result)


# 2 - misol
import re

text = "Bu (birinchi) va (ikkinchi) qavs"

res = re.findall(r'\((.*?)\)', text)
print(result)



# 3 - misol
def chekc_email(email):
    if '@' not in email:
        return False

    parts = email.split('@')

    if len(parts) != 2:
        return  False

    username, domain = parts

    if username == "" or "." not in domain:
        return False

    return True

print(chekc_email('test@gmail.com'))
print(chekc_email('username@gmail.com'))
print(chekc_email('data@gmail.com'))



# 4 - misol
def unique_chars(text):
    result = ""

    for char in text:
        if char not in result:
            result += char

    return result

print(unique_chars('salom'))


# 5 - misol
def is_palindrom(text):
    text = text.lower()
    text = text.replace(" ", " ")

    return text == text[::-1]

print(is_palindrom('salom'))
print(is_palindrom('python'))



# 6 - misol
text = "bu harakat, bu tanlov, bu natija"
print(text)

result = text.count('bu')
print(result)



# 7 - misol
def formatlash(matn):
    return "-".join(matn[i:i+3] for i in range(0, len(matn), 3))

print(formatlash("1234567890"))

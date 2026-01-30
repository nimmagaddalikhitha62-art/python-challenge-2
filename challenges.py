student_id=input("ID:")
email=input("Email:")
password=input("Password:")
referral=input("Referral:")
id_valid = (
    len(student_id) == 7 and
    student_id.startswith("CSE") and
    student_id[3] == '-' and
    student_id[4].isdigit() and
    student_id[5].isdigit() and
    student_id[6].isdigit()
)
email_valid = (
    '@' in email and
    '.' in email and
    email[0] != '@' and
    email[-1] != '@' and
    email.endswith(".edu")
)
password_valid = (
    len(password) >= 8 and
    password[0].isupper() and
    (
        '0' in password or '1' in password or '2' in password or
        '3' in password or '4' in password or '5' in password or
        '6' in password or '7' in password or '8' in password or
        '9' in password
    )
)
referral_valid = (
    len(referral) == 6 and
    referral.startswith("REF") and
    referral[3].isdigit() and
    referral[4].isdigit() and
    referral[5] == '@'
)
if id_valid and email_valid and password_valid and referral_valid:
    print("APPROVED")
else:
    print("REJECTED")
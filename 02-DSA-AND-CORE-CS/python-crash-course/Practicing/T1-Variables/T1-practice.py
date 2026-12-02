print( "*"*50)
lead_email=" JOHN.DOE@COMPANY.COM "
clean_mail=lead_email.strip().lower()
print("Cleaned Mail: "+clean_mail)
domain=clean_mail.split("@")[1].split(".")
print(f"Domain: {domain}")
print( "*"*50)



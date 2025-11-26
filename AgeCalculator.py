from datetime import date

#Input Birthday
day = int(input("Enter your Birth day (1-31): "))
month = int(input("Enter your birth month(1-12): "))
year = int(input("Enter your birth year: "))

birthDate = date(year, month, day)
today = date.today()

#Calculations
ageDays = (today - birthDate).days
years = ageDays // 365
months = (ageDays % 365) // 30
days = (ageDays % 365) % 30

print(f"You are {years} years, {months} months and {days} days old!!!")

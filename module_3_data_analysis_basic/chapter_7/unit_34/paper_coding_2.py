import datetime
year,month,day=input("Enter a date to find anniversary(yyyy,m,d): ").split()
d=datetime.datetime(int(year),int(month),int(day))
delta=datetime.timedelta(days=100)
print(d+delta)
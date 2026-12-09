date = input("Doğum tarihinizi girin (şu formatta: YYYYMMDD veya YYYYDDMM, 8 basamaklı): ")
if len(date) != 8 or not date.isdigit():
    print("Yalnış format.")
else:
    while len(date) > 1:
        the_sum = 0
        for dig in date:
            the_sum += int(dig)
        print(date)
        date = str(the_sum)
    print("Yaşam rakamınız: " + date)
	

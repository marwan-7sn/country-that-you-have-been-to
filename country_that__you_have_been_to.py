country_input=input ("enter  the countries that you have been  or you wish to visit separated by comma (,) : \n")
country=country_input.split(",")
for c in country :
    print(f"\n {c} \n")
    country__yes_or_no=input(f"have you been to this country{c} (yes or no) \n")
    if country__yes_or_no.lower() == "yes" :
        print("\n I wish that you have enjoyed in this country   \n")
    
    else :
       print('\n I wish that you visit this country soon \n')
    print("---------- \n")
print('print enter to exit the app................')
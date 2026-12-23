customer_List = ["Sara Ahmadi","Ali Rezaee","Bahar Sadr","Ahmad Majedpoor","Iman Mohammadi","Mina Bavandpoor","Mohammad Alimoradi","Majid Rafiee","Sima Sefidiyan"] 
customer_Special = ["Vahid Abdoli","Ali Rezaee","Bahar Sadr","Sima Sefidiyan"] 

res=filter(lambda cus:cus in customer_Special,customer_List)
print("Output")
print("-------------")
print(list(res))
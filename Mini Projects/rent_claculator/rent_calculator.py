#Rent Calculator    ,  date:25/8/2025

#rent of flat ?
#food of per person?
#electricity_unit_spend ?
#charge_per_unit ?
#person_living_in_room ?


#output
#Total amount you have to pay ?

rent = int(input(" Enter rent of flat = "))
food = int(input("Enter food of per person = "))
electricity_unit_spend = int(input("Enter Electricity spred = "))
charge_per_unit = int(input("Enter Charge Per Unit = "))
Pesons_living_in_room = int(input("Enter How Many Person Living in a Room = "))



total_bill = electricity_unit_spend * charge_per_unit

Total_amount = (rent+food+total_bill) //  Pesons_living_in_room

print("Each Person will pay = ", Total_amount)

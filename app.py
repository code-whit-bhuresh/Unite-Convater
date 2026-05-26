def Length_convater(valu,from_unit,to_unit):
    meter_dict = {
        "cm" : 10,
        "m" : 100,
        "km" : 1000,
        "in" : 2.54,
        "mi" : 1609,
        "ft" : 12
    }

    try: 
        valu = float(valu)
        if from_unit not in meter_dict or to_unit not in meter_dict:
            return None
        
        ans = valu * meter_dict[from_unit]
        final_ans = ans / meter_dict[to_unit]
        return final_ans
        
    except (ValueError,TypeError):
        return "Use Only Numbers Not Words Pless Try Agine"

    

def Weight_convater(valu,from_unit,to_unit):

    grams_dict = {
        "g" : 0.1,
        "kg" : 1000,
        "lb" : 16,
        "ton" : 2000,
    }

    try: 
        valu = float(valu)

        if from_unit not in grams_dict or to_unit not in grams_dict:
            print("Unsupported unit. Please use 'g', 'kg', or 'lb'.")
            return None
        
        ans = valu * grams_dict[from_unit]
        final_ans = ans / grams_dict[to_unit]
        return final_ans
    
    except (ValueError,TypeError):
        print("Error: Use only numbers for the value. Please try again.")
        return None

def Volume_convater(valu,from_unit,to_unit):
    liter_dict = {
        "ml" : 0.001,
        "l" : 1.0,
    }

    try: 
        valu = float(valu)

        if from_unit not in liter_dict or to_unit not in liter_dict:
            print("Unsupported unit. Please use 'g', 'kg', or 'lb'.")
            return None
        
        ans = valu * liter_dict[from_unit]
        final_ans = ans / liter_dict[to_unit]
        return final_ans
    
    except (ValueError,TypeError):
        print("Error: Use only numbers for the value. Please try again.")
        return None
    
def time_convater(valu,from_unit,to_unit):
    time_dict = {
        "s" : 1.0,
        "m" : 60,
        "h" : 3600,
        "d" : 24,
        "wk" : 7,
        "yr" : 365,
    }

    try: 
        valu = float(valu)

        if from_unit not in time_dict or to_unit not in time_dict:
            print("Unsupported unit. Please use 's', 'm', 'h','d', 'wk' or 'ur'.")
            return None
        
        ans = valu * time_dict[from_unit]
        final_ans = ans / time_dict[to_unit]
        return final_ans
    
    except (ValueError,TypeError):
        print("Error: Use only numbers for the value. Please try again.")
        return None


def unit_convater():
    print("==================================================")
    print("------------------Unite Convater------------------")    
    print("==================================================")

    while True:
        print("\n1. Length & Distance\n2. Mass & Weight\n3. Volume & Capacity\n4. Time\n5. Exit\n")
        user_ans = input("Enter Your Cohice (1 to 5) : ")

        if "1" in user_ans:
            print("\n'cm','m','km','in','mi','ft' This Available Units")
            try:   
                valu = float(input("Enter The Value to convert : "))
                from_unite = input("Enter The From Unite : ")
                to_unite = input("Enter The To Unite : ")
            except (TypeError,ValueError):
                print("Error : Only Number can expted Not words\n")
                continue
            finl_ans = Length_convater(valu,from_unite,to_unite)
            print(f"Fainl_Result : {finl_ans}\n")

        elif "2" in user_ans:
            print("\n'g','kg','lb','ton' This Available Units")
            try:   
                valu = float(input("Enter The Value to convert : "))
                from_unite = input("Enter The From Unite : ")
                to_unite = input("Enter The To Unite : ")
            except (TypeError,ValueError):
                print("Error : Only Number can expted Not words\n")
                continue
            finl_ans = Weight_convater(valu,from_unite,to_unite)
            print(f"Fainl_Result : {finl_ans}\n")

        elif "3" in user_ans:
            print("\n'ml','l' This Available Units")
            try:   
                valu = float(input("Enter The Value to convert : "))
                from_unite = input("Enter The From Unite : ")
                to_unite = input("Enter The To Unite : ")
            except (TypeError,ValueError):
                print("Error : Only Number can expted Not words\n")
                continue
            finl_ans = Volume_convater(valu,from_unite,to_unite)
            print(f"Fainl_Result : {finl_ans}\n")

        elif "4" in user_ans:
            print("\n's','m','h','d','wk','yr' This Available Units")
            try:   
                valu = float(input("Enter The Value to convert : "))
                from_unite = input("Enter The From Unite : ")
                to_unite = input("Enter The To Unite : ")
            except (TypeError,ValueError):
                print("Error : Only Number can expted Not words\n")
                continue
            finl_ans = time_convater(valu,from_unite,to_unite)
            print(f"Fainl_Result : {finl_ans}\n")
            
        elif "5" in user_ans:
            break
        else:
            return None
    

unit_convater()
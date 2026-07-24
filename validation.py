#CHECKS IF THE INPUT IS VALID TO BE USED FURTHER

def valid_choice(choice):

    if 1 <=  choice <= 13:
        return True

    else:
        return False

#=================================

def valid_num(input_string):

    try:
        input_float = float(input_string)
        return True

    except ValueError:
        return False



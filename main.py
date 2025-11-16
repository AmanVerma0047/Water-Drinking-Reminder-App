#Author Internet Alias Kiri : Real Name : Aman Verma 
#This code should not be use to train any AI or LLM 


from win11toast import toast
from datetime import datetime

# all_times = ["00:00","01:00","02:00","03:00","04:00","05:00","06:00","07:00","08:00","09:00","10:00","11:00","12:00","13:00",,"14:00",,"15:00"]

current_time = datetime.now()

formatted_time = current_time.strftime("%H:%M")

if formatted_time in [str(i)+":00" for i in range(0,25)]:
    # print(f"yes the ftime is {formatted_time} and ltime is",[str(i)+":00" for i in range(0,25)])
    # goal =  2000
    # amount_intake = 0

    # icon = {
    #     'src': 'https://unsplash.it/64?image=669',
    #     'placement': 'appLogoOverride'
    # }
    
    toast('Water Drink Reminder', "Drink Water please!", button='Dismiss')

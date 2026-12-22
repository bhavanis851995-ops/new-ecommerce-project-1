import pandas as pd
date_string="2026-11-02"
correct_date=pd.to_datetime(date_string)
print(correct_date)
print(type(correct_date))



